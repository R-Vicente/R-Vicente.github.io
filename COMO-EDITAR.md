# Como editar o site

O site é gerado por `build.py` a partir de três pastas. **Não se edita `docs/` à mão**: é apagada e refeita a cada build.

```
pip install -r requirements.txt   # uma vez
python build.py                   # gera docs/
```

Depois abre `docs/index.html` no browser para ver o resultado.

## Línguas

- Português é a língua por omissão e fica na raiz (`docs/index.html`).
- Inglês fica em `docs/en/`.
- Cada página tem um ficheiro de texto por língua: `content/pt/about.yaml` e `content/en/about.yaml` têm a mesma estrutura, só muda o texto.
- O botão PT | EN só aparece quando a página existe nas duas línguas. Liga sempre à mesma página na outra língua.
- Um artigo pode existir só numa língua: basta não criar o ficheiro da outra.
- As línguas estão definidas em `LANGS`, no início de `build.py`.

## Onde está cada coisa

| Quero mudar… | Ficheiro |
|---|---|
| Menu, rodapé, faixa, textos comuns | `content/<língua>/site.yaml` |
| Texto de uma página | `content/<língua>/<página>.yaml` |
| Um artigo | `content/notes/<slug>.<língua>.html` |
| Estrutura HTML de uma página | `templates/<página>.html` |
| Topo / rodapé (HTML) | `templates/partials/` |
| CSS, JS, imagens | `static/` |

Os textos nos `.yaml` são HTML: `&` escreve-se `&amp;`, itálico `<i>…</i>`, links `<a href="…">…</a>`.
Links entre páginas escrevem-se relativos (`projects.html#isca-k`), sem `../`.

## Novo artigo

1. Copiar `content/notes/_template.en.html` para `content/notes/<slug>.pt.html` (ou `.en.html`). Para ter as duas línguas, criar os dois ficheiros com o mesmo `<slug>`.
2. Preencher o cabeçalho entre `---` (título, lede, categoria, data `AAAA-MM`, minutos, resumo) e apagar `listed: false` e `output:`.
3. Pôr a miniatura em `static/img/notes/<slug>.svg`.
4. `python build.py`. A lista em Notes & Insights e os filtros de categoria actualizam-se sozinhos.
5. O cartão na Home é escolhido à mão em `content/<língua>/index.yaml`.

As figuras dos artigos são SVG dentro do próprio HTML do artigo. Na versão PT os textos das figuras estão traduzidos e os números seguem a norma portuguesa (1696 €, 10 000 €, 4,9%).
