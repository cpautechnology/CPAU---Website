/* CPAU website script.
   The site works without JavaScript. This file adds friendly form checks and
   shows or hides form sections depending on earlier answers (conditional fields).
   Forms marked data-preview (the plain HTML version) do not send anything.
   In the WordPress theme, forms post to WordPress, which emails CPAU. */
(function () {
  function setStatus(form, text) {
    var box = form.querySelector('.form-status');
    if (!box) return;
    box.textContent = text;
    box.classList.add('show');
  }

  /* ---------- Conditional fields ----------
     <div data-when="membership_type=Full Member,Student Member"> shows only for those answers.
     <div data-when-not="country=Uganda"> shows for any answer except those.
     Hidden fields are disabled, so they are neither checked nor sent. */
  function currentValue(form, name) {
    var checked = form.querySelector('[name="' + name + '"]:checked');
    if (checked) return checked.value;
    var field = form.querySelector('select[name="' + name + '"], input[name="' + name + '"]:not([type=radio]):not([type=checkbox])');
    return field ? field.value : '';
  }
  function applyConditions(form) {
    form.querySelectorAll('[data-when], [data-when-not]').forEach(function (box) {
      var rule = box.getAttribute('data-when') || box.getAttribute('data-when-not');
      var name = rule.split('=')[0];
      var values = rule.slice(name.length + 1).split(',');
      var match = values.indexOf(currentValue(form, name)) !== -1;
      var show = box.hasAttribute('data-when') ? match : !match;
      box.hidden = !show;
      box.querySelectorAll('input, select, textarea').forEach(function (f) { f.disabled = !show; });
    });
  }

  /* ---------- Checks ---------- */
  function problemFor(form, field) {
    if (field.disabled) return '';
    var msg = field.dataset.msg || 'Please fill this in.';
    if (field.type === 'radio') {
      return form.querySelector('[name="' + field.name + '"]:checked') ? '' : (field.dataset.msg || 'Please choose one.');
    }
    if (field.type === 'checkbox' && field.required && !field.checked) return msg;
    if (field.type === 'file') {
      if (field.required && !field.files.length) return field.dataset.msg || 'Please attach this file.';
      var max = parseFloat(field.dataset.maxMb || '0');
      for (var i = 0; i < field.files.length; i++) {
        if (max && field.files[i].size > max * 1024 * 1024) return 'This file is over ' + max + ' MB. Please attach a smaller copy.';
      }
      return '';
    }
    if (field.required && !String(field.value).trim()) return msg;
    if (field.type === 'email' && field.value && field.value.indexOf('@') < 1) return 'This email address looks incomplete.';
    if (field.minLength > 0 && field.value && field.value.length < field.minLength) return 'Please use at least ' + field.minLength + ' characters.';
    if (field.dataset.match) {
      var other = form.querySelector('[name="' + field.dataset.match + '"]');
      if (other && other.value !== field.value) return 'The passwords don\'t match.';
    }
    return '';
  }

  document.querySelectorAll('form[data-cpau-form]').forEach(function (form) {
    applyConditions(form);
    form.addEventListener('change', function () { applyConditions(form); });

    form.addEventListener('submit', function (event) {
      var problems = [];
      var seenGroups = {};
      form.querySelectorAll('[required], [data-max-mb], [data-match], [minlength]').forEach(function (field) {
        if (field.type === 'radio') {
          if (seenGroups[field.name]) return;
          seenGroups[field.name] = true;
        }
        var ids = (field.getAttribute('aria-describedby') || '').split(/\s+/).filter(Boolean);
        var errorId = ids.filter(function (id) { return /-e$/.test(id); })[0] || ids[0];
        var errorEl = errorId ? document.getElementById(errorId) : null;
        var message = problemFor(form, field);
        if (errorEl) errorEl.textContent = message;
        if (message) problems.push(field);
      });

      if (problems.length) {
        event.preventDefault();
        setStatus(form, 'A few details are missing or need another look. Please check the fields marked above.');
        problems[0].focus();
        return;
      }
      if (form.hasAttribute('data-preview')) {
        event.preventDefault();
        setStatus(form, form.dataset.success || 'Thank you.');
      }
      // Otherwise the form submits normally.
    });
  });

  // Pre-select a session when a page is opened from an event link (?e=0, 1, 2…)
  var e = new URLSearchParams(window.location.search).get('e');
  if (e !== null && /^\d+$/.test(e)) {
    document.querySelectorAll('select[name="session"]').forEach(function (sel) {
      var i = parseInt(e, 10) + 1;
      if (i < sel.options.length) sel.selectedIndex = i;
    });
  }
})();

/* Open a committee dropdown when a link points at it, e.g. committees.html#c-finance */
(function () {
  function openFromHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    var el = id && document.getElementById(id);
    if (el && el.tagName === 'DETAILS') { el.open = true; el.scrollIntoView({ block: 'start' }); }
  }
  openFromHash();
  window.addEventListener('hashchange', openFromHash);
})();

/* Inline dropdowns: a button in a sentence that shows or hides a list. The list stays visible if JavaScript is off */
document.querySelectorAll('.inline-toggle[aria-controls]').forEach(function (btn) {
  var list = document.getElementById(btn.getAttribute('aria-controls'));
  if (!list) return;
  list.hidden = true;
  btn.addEventListener('click', function () {
    var open = btn.getAttribute('aria-expanded') === 'true';
    btn.setAttribute('aria-expanded', String(!open));
    list.hidden = open;
  });
});

/* Leadership cards: the role title opens a short profile panel */
(function () {
  var dlg = document.querySelector('.profile-dlg');
  if (!dlg || typeof dlg.showModal !== 'function') return;
  document.querySelectorAll('[data-profile]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      dlg.querySelector('.pd-ph').textContent = a.dataset.initials;
      dlg.querySelector('#pd-name').textContent = a.dataset.name;
      dlg.querySelector('.pd-role').textContent = a.dataset.role;
      dlg.showModal();
    });
  });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
})();

/* District list follows the chosen region (works on phones, where hidden options are not supported) */
document.querySelectorAll('select[data-filter-by]').forEach(function (sel) {
  var form = sel.form;
  if (!form) return;
  var name = sel.getAttribute('data-filter-by');
  var first = sel.options[0] ? sel.options[0].cloneNode(true) : null;
  var groups = Array.prototype.map.call(sel.querySelectorAll('optgroup'), function (g) { return g.cloneNode(true); });
  function render() {
    var picked = form.querySelector('[name="' + name + '"]');
    var region = picked ? picked.value : '';
    var keep = sel.value;
    sel.innerHTML = '';
    if (first) sel.appendChild(first.cloneNode(true));
    groups.forEach(function (g) {
      if (!region || g.getAttribute('data-group') === region) sel.appendChild(g.cloneNode(true));
    });
    sel.value = keep;
    if (sel.value !== keep) sel.value = '';
  }
  form.addEventListener('change', function (e) { if (e.target.name === name) render(); });
  render();
});

/* "Request a Media Comment" opens the contact form with Media request chosen */
(function () {
  if (location.hash !== '#media-request') return;
  var topic = document.querySelector('select[name="topic"]');
  if (!topic) return;
  topic.value = 'Media request';
  var form = topic.form;
  if (form) { form.scrollIntoView({ block: 'start' }); var first = form.querySelector('input[name="name"]'); if (first) first.focus({ preventScroll: true }); }
})();

/* Guide cards turn over to show the full guide, and back again */
document.querySelectorAll('.flips').forEach(function (wrap) {
  wrap.classList.add('flippable');
  wrap.querySelectorAll('.flip').forEach(function (card) {
    var front = card.querySelector('.front'), back = card.querySelector('.back');
    var open = card.querySelector('.front .flip-btn'), close = card.querySelector('.back .flip-btn');
    function set(flipped) {
      card.classList.toggle('flipped', flipped);
      open.setAttribute('aria-expanded', String(flipped));
      front.inert = flipped; back.inert = !flipped;
      front.setAttribute('aria-hidden', String(flipped)); back.setAttribute('aria-hidden', String(!flipped));
      (flipped ? close : open).focus({ preventScroll: true });
    }
    back.inert = true; back.setAttribute('aria-hidden', 'true');
    open.addEventListener('click', function () { set(true); });
    close.addEventListener('click', function () { set(false); });
  });
});

/* Our Values: CPAU is P ▪ I ▪ I ▪ I ▪ E ▪ E. A letter lights up its value, and a value lights up its letter */
(function () {
  var letters = document.querySelectorAll('.vacro-l');
  if (!letters.length) return;
  var items = document.querySelectorAll('.vring li');
  function show(i) {
    letters.forEach(function (l, k) { l.classList.toggle('on', k === i); l.setAttribute('aria-pressed', k === i ? 'true' : 'false'); });
    items.forEach(function (li, k) { li.classList.toggle('on', k === i); });
  }
  letters.forEach(function (l, i) {
    l.setAttribute('aria-pressed', 'false');
    l.addEventListener('click', function () {
      show(i);
      if (items[i] && window.matchMedia('(max-width: 900px)').matches) items[i].scrollIntoView({ block: 'nearest', behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
    l.addEventListener('mouseenter', function () { show(i); });
    l.addEventListener('focus', function () { show(i); });
  });
  items.forEach(function (li, i) { li.addEventListener('mouseenter', function () { show(i); }); });
  var wrap = document.querySelector('.vring');
  if (wrap) wrap.addEventListener('mouseleave', function () { show(-1); });
})();

