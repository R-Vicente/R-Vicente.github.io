"""Gera o site estático em docs/ a partir de templates/ e content/.

Uso:  python build.py

- templates/   estrutura HTML (Jinja2), partilhada por todas as línguas
- content/<lang>/*.yaml   textos de cada página, um ficheiro por página e por língua
- content/notes/<slug>.<lang>.html   artigos: cabeçalho YAML entre '---' + corpo HTML
- static/      css, js e imagens, copiados tal como estão
"""

import posixpath
import re
import shutil
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
STATIC = ROOT / "static"
OUT = ROOT / "docs"

# Línguas publicadas e pasta de cada uma dentro de docs/ ("" = raiz).
# A primeira é a língua por omissão (x-default).
LANGS = {"pt": "", "en": "en/"}
SITE_URL = "https://r-vicente.github.io/"

# Páginas: nome do ficheiro de saída -> template. O texto vem de content/<lang>/<nome>.yaml
PAGES = ["index", "about", "experience", "publications", "projects", "notes"]

MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
    "pt": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
           "agosto", "setembro", "outubro", "novembro", "dezembro"],
}


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def format_date(value, lang, short=False):
    """'2026-12' -> 'December 2026' / 'dezembro de 2026'; com dia -> '11 December 2026'.
    short=True -> 'Dec 2026' / 'dez 2026'."""
    parts = [int(p) for p in str(value).split("-")]
    month = MONTHS[lang][parts[1] - 1]
    if short:
        return f"{month[:3]} {parts[0]}"
    sep = " de " if lang == "pt" else " "
    if len(parts) == 3:
        return f"{parts[2]}{sep}{month}{sep}{parts[0]}"
    return f"{month}{sep}{parts[0]}"


def load_notes(lang):
    """Lê os artigos de uma língua, do mais recente para o mais antigo."""
    notes = []
    for path in sorted(CONTENT.glob(f"notes/*.{lang}.html")):
        text = path.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
        if not m:
            raise ValueError(f"{path.name}: falta o cabeçalho entre '---'")
        meta = yaml.safe_load(m.group(1))
        meta["slug"] = path.name.split(".")[0]
        meta["body"] = m.group(2).rstrip("\n")
        meta.setdefault("listed", True)
        notes.append(meta)
    notes.sort(key=lambda n: str(n["date"]), reverse=True)
    return notes


def build():
    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=False,  # os textos em YAML são HTML (ex.: &amp;, <i>, <a>)
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
        undefined=StrictUndefined,
    )
    env.filters["date"] = lambda v, lang, short=False: format_date(v, lang, short)

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)

    # 1.º passo: que páginas existem em cada língua (caminho dentro de docs/)
    plan = []  # (lang, template, caminho de saída relativo à pasta da língua, dados)
    for lang in LANGS:
        for name in PAGES:
            plan.append((lang, f"{name}.html", f"{name}.html",
                         load_yaml(CONTENT / lang / f"{name}.yaml")))
        for note in load_notes(lang):
            plan.append((lang, "note.html", note.get("output", f"notes/{note['slug']}.html"), note))
    exists = {}  # caminho relativo à pasta da língua -> {lang: caminho em docs/}
    for lang, _, rel, _ in plan:
        exists.setdefault(rel, {})[lang] = LANGS[lang] + rel

    # 2.º passo: gerar
    sites = {lang: load_yaml(CONTENT / lang / "site.yaml") for lang in LANGS}
    notes = {lang: load_notes(lang) for lang in LANGS}
    for lang, template, rel, page in plan:
        out_path = LANGS[lang] + rel
        here = posixpath.dirname(out_path) or "."
        root = "../" * out_path.count("/")
        # Versões desta página em cada língua (botão PT | EN e hreflang).
        # Só há botão quando existe mais do que uma.
        versions = [
            {"lang": l, "href": posixpath.relpath(p, here), "url": SITE_URL + p,
             "label": l.upper(), "current": l == lang}
            for l, p in sorted(exists[rel].items(), key=lambda kv: list(LANGS).index(kv[0]))
        ]
        html = env.get_template(template).render(
            lang=lang, site=sites[lang], page=page, notes=notes[lang],
            base="../" * rel.count("/"), root=root,
            versions=versions if len(versions) > 1 else [],
        )
        out = OUT / out_path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8", newline="\n")

    count = len(plan)
    print(f"{count} páginas geradas em {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    build()
