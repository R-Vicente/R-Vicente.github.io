// Filters the notes list by category.
(function () {
  var chips = document.querySelectorAll('.chip');
  var notes = document.querySelectorAll('.note');
  var empty = document.querySelector('.listing-note');
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var f = chip.getAttribute('data-filter');
      chips.forEach(function (c) { c.classList.toggle('is-active', c === chip); });
      var shown = 0;
      notes.forEach(function (n) {
        var on = f === 'all' || n.getAttribute('data-cat') === f;
        n.hidden = !on; if (on) shown++;
      });
      if (empty) empty.hidden = shown > 0;
    });
  });
})();
