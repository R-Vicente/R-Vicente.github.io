// Dropdown menus: open on click, close on outside click or Escape.
document.querySelectorAll('.menu > li > button').forEach(function (btn) {
  btn.addEventListener('click', function (e) {
    e.stopPropagation();
    var li = btn.parentElement;
    var isOpen = li.classList.contains('open');
    document.querySelectorAll('.menu > li.open').forEach(function (o) {
      o.classList.remove('open');
      o.querySelector('button').setAttribute('aria-expanded', 'false');
    });
    if (!isOpen) { li.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); }
  });
});
document.addEventListener('click', function () {
  document.querySelectorAll('.menu > li.open').forEach(function (o) { o.classList.remove('open'); });
});
document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') document.querySelectorAll('.menu > li.open').forEach(function (o) { o.classList.remove('open'); });
});
// Mobile menu toggle
var burger = document.querySelector('.burger');
if (burger) burger.addEventListener('click', function (e) {
  e.stopPropagation();
  var bar = document.querySelector('.topbar');
  bar.classList.toggle('nav-open');
  burger.setAttribute('aria-expanded', bar.classList.contains('nav-open'));
});
