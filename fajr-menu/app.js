/* Fajr menu. Everything on the page is rendered from menu.json. */
(function () {
  'use strict';

  var LANG_KEY = 'fajr-lang';

  var UI = {
    ar: {
      title: 'فجر | قائمة الطلبات',
      skip: 'انتقل إلى القائمة',
      home: 'فجر، العودة للأعلى',
      search: 'بحث',
      searchLabel: 'ابحث في القائمة',
      searchPlaceholder: 'ابحث عن مشروب أو حلى',
      searchClose: 'إغلاق البحث',
      sections: 'الأقسام',
      picks: 'اختيارات فجر',
      langSwitch: 'Switch to English',
      langBtn: 'EN',
      cal: 'سعرة',
      tags: { new: 'جديد', iced: 'بارد', hot: 'حار' },
      soldout: 'نفد اليوم',
      allergens: 'مسببات الحساسية',
      noAllergens: 'لا يحتوي على الحليب أو المكسرات أو الجلوتين أو البيض أو السمسم',
      allergenNames: { milk: 'حليب', nuts: 'مكسرات', gluten: 'جلوتين', eggs: 'بيض', sesame: 'سمسم' },
      calories: 'السعرات الحرارية',
      noResults: 'لا توجد نتائج لـ',
      results: function (n) { return n === 1 ? 'نتيجة واحدة' : n === 2 ? 'نتيجتان' : n + ' نتائج'; },
      openNow: 'مفتوح الآن',
      closedNow: 'مغلق الآن',
      closesAt: 'يغلق',
      opensAt: 'يفتح',
      today: 'اليوم',
      hoursLabel: 'ساعات العمل',
      daily: 'يوميًا',
      friday: 'الجمعة',
      am: 'ص', pm: 'م',
      maps: 'الموقع',
      whatsapp: 'واتساب',
      instagram: 'إنستغرام',
      demo: 'قائمة تجريبية، محتوى للعرض فقط',
      loadError: 'تعذّر تحميل القائمة. حدّث الصفحة للمحاولة مرة أخرى.',
      sep: '، '
    },
    en: {
      title: 'Fajr | Menu',
      skip: 'Skip to menu',
      home: 'Fajr, back to top',
      search: 'Search',
      searchLabel: 'Search the menu',
      searchPlaceholder: 'Search drinks or desserts',
      searchClose: 'Close search',
      sections: 'Sections',
      picks: 'Fajr picks',
      langSwitch: 'التبديل إلى العربية',
      langBtn: 'ع',
      cal: 'cal',
      tags: { new: 'New', iced: 'Iced', hot: 'Hot' },
      soldout: 'Sold out today',
      allergens: 'Allergens',
      noAllergens: 'Contains no milk, nuts, gluten, eggs or sesame',
      allergenNames: { milk: 'Milk', nuts: 'Nuts', gluten: 'Gluten', eggs: 'Eggs', sesame: 'Sesame' },
      calories: 'Calories',
      noResults: 'No results for',
      results: function (n) { return n === 1 ? '1 result' : n + ' results'; },
      openNow: 'Open now',
      closedNow: 'Closed now',
      closesAt: 'Closes',
      opensAt: 'Opens',
      today: 'Today',
      hoursLabel: 'Opening hours',
      daily: 'Daily',
      friday: 'Friday',
      am: 'am', pm: 'pm',
      maps: 'Location',
      whatsapp: 'WhatsApp',
      instagram: 'Instagram',
      demo: 'Demo menu, sample content',
      loadError: 'The menu could not load. Refresh the page to try again.',
      sep: ', '
    }
  };

  var ICONS = {
    pin: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.3"/></svg>',
    chat: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 19.5l1.2-3.6A7.5 7.5 0 1 1 8.4 18.6Z"/></svg>',
    camera: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="3.8"/><circle cx="17" cy="7" r=".6" fill="currentColor"/></svg>'
  };

  var DAY_KEYS = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'];

  var state = {
    data: null,
    lang: document.documentElement.lang === 'en' ? 'en' : 'ar',
    openId: null,
    query: '',
    activeCat: null,
    lockObserver: false
  };

  var $ = function (id) { return document.getElementById(id); };
  var els = {
    chips: $('chips'), menu: $('menu'), status: $('status'),
    picksRow: $('picksRow'), heroImg: $('heroImg'), heroTagline: $('heroTagline'), heroHours: $('heroHours'),
    footerHours: $('footerHours'), footerLinks: $('footerLinks'),
    searchToggle: $('searchToggle'), searchBar: $('searchBar'), searchInput: $('searchInput'), searchClose: $('searchClose'),
    langToggle: $('langToggle')
  };

  function t() { return UI[state.lang]; }
  function f(obj, key) { return obj[key + '_' + state.lang] || obj[key + '_ar'] || ''; }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  /* ---------- Hours (Riyadh time, whatever the phone's time zone) ---------- */

  function riyadhNow() {
    var tz = (state.data && state.data.cafe.timezone) || 'Asia/Riyadh';
    try {
      var parts = new Intl.DateTimeFormat('en-US', {
        timeZone: tz, weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
      }).formatToParts(new Date());
      var o = {};
      parts.forEach(function (p) { o[p.type] = p.value; });
      return { day: DAY_KEYS.indexOf(o.weekday.toLowerCase().slice(0, 3)), mins: (+o.hour % 24) * 60 + +o.minute };
    } catch (e) {
      var d = new Date();
      return { day: d.getDay(), mins: d.getHours() * 60 + d.getMinutes() };
    }
  }

  function hoursFor(day) {
    var h = state.data.cafe.hours || {};
    return h[DAY_KEYS[day]] || h['default'] || null;
  }

  function toMins(hhmm) { var p = hhmm.split(':'); return +p[0] * 60 + +p[1]; }

  function fmtTime(hhmm) {
    var m = toMins(hhmm) % 1440, h = Math.floor(m / 60), mm = m % 60;
    var suffix = h < 12 ? t().am : t().pm;
    var h12 = h % 12 === 0 ? 12 : h % 12;
    return h12 + ':' + (mm < 10 ? '0' : '') + mm + ' ' + suffix;
  }

  // A time as HTML. In English the time is isolated LTR; in Arabic it must flow with the RTL text,
  // otherwise "1:00 ص" displays backwards.
  function timeHTML(hhmm) {
    return '<span class="num"' + (state.lang === 'en' ? ' dir="ltr"' : '') + '>' + esc(fmtTime(hhmm)) + '</span>';
  }

  function fmtRange(hrs) {
    return timeHTML(hrs.open) + ' – ' + timeHTML(hrs.close);
  }

  // Is the café open at this moment? Handles closing after midnight (e.g. 06:00 to 01:00).
  function openState() {
    var now = riyadhNow();
    var today = hoursFor(now.day);
    var yesterday = hoursFor((now.day + 6) % 7);
    if (yesterday) {
      var yo = toMins(yesterday.open), yc = toMins(yesterday.close);
      if (yc <= yo && now.mins < yc) return { open: true, hrs: yesterday };
    }
    if (today) {
      var o = toMins(today.open), c = toMins(today.close);
      var open = c <= o ? now.mins >= o : (now.mins >= o && now.mins < c);
      return { open: open, hrs: today, before: now.mins < o };
    }
    return { open: false, hrs: null };
  }

  function renderHours() {
    var s = openState(), u = t();
    if (!s.hrs) { els.heroHours.innerHTML = ''; return; }
    var label = s.open
      ? u.openNow + ' · ' + u.closesAt + ' ' + timeHTML(s.hrs.close)
      : u.closedNow + (s.before ? ' · ' + u.opensAt + ' ' + timeHTML(s.hrs.open) : '');
    // "Today" means the current business day: after midnight, that is still yesterday's opening.
    var today = s.hrs;
    els.heroHours.innerHTML =
      '<span class="open-state' + (s.open ? ' is-open' : '') + '"><span class="dot" aria-hidden="true"></span>' + label + '</span>' +
      (today ? '<span>' + u.today + ': ' + fmtRange(today) + '</span>' : '');

    // Footer: the full week in two lines (default + any day that differs).
    var h = state.data.cafe.hours || {}, lines = [];
    if (h['default']) lines.push('<strong>' + u.daily + '</strong> ' + fmtRange(h['default']));
    if (h.fri) lines.push('<strong>' + u.friday + '</strong> ' + fmtRange(h.fri));
    els.footerHours.innerHTML = '<span class="visually-hidden">' + u.hoursLabel + ': </span>' + lines.join('<br>');
  }

  /* ---------- Rendering ---------- */

  function priceHTML(item) {
    var u = t(), cur = f(state.data.cafe, 'currency');
    return '<span class="num">' + esc(item.price) + '</span> <span class="cur">' + esc(cur) + '</span>';
  }

  function calHTML(item) {
    return '<span class="num">' + esc(item.calories) + '</span> ' + t().cal;
  }

  function tagsHTML(item) {
    var u = t(), out = '';
    (item.tags || []).forEach(function (tag) {
      if (u.tags[tag]) out += '<span class="tag tag--' + esc(tag) + '">' + u.tags[tag] + '</span>';
    });
    if (item.available === false) out += '<span class="tag tag--soldout">' + u.soldout + '</span>';
    return out;
  }

  function panelHTML(item) {
    var u = t();
    var allergens = (item.allergens || []).map(function (a) { return u.allergenNames[a] || a; });
    var html = '<p class="item__full">' + esc(f(item, 'desc')) + '</p>';
    if (item.options) {
      html += '<p class="panel__row"><span class="panel__label">' + esc(f(item.options, 'label')) + ':</span> ' +
        esc((item.options['choices_' + state.lang] || item.options.choices_ar || []).join(u.sep)) + '</p>';
    }
    html += '<p class="panel__row"><span class="panel__label">' + u.allergens + ':</span> ' +
      (allergens.length ? esc(allergens.join(u.sep)) : u.noAllergens) + '</p>';
    html += '<p class="panel__row"><span class="panel__label">' + u.calories + ':</span> ' + calHTML(item) + '</p>';
    return html;
  }

  function itemHTML(item) {
    var soldout = item.available === false;
    var open = state.openId === item.id;
    var pid = 'panel-' + item.id;
    return '<li class="item' + (soldout ? ' is-soldout' : '') + (open ? ' is-open' : '') + '" id="item-' + esc(item.id) + '" data-id="' + esc(item.id) + '">' +
      '<button class="item__btn" type="button" aria-expanded="' + open + '" aria-controls="' + esc(pid) + '">' +
        '<span class="item__main">' +
          '<span class="item__name"><span class="item__label">' + esc(f(item, 'name')) + '</span>' + tagsHTML(item) + '</span>' +
          '<span class="item__desc">' + esc(f(item, 'desc')) + '</span>' +
        '</span>' +
        '<span class="item__side">' +
          '<span class="item__price">' + priceHTML(item) + '</span>' +
          '<span class="item__cal">' + calHTML(item) + '</span>' +
        '</span>' +
      '</button>' +
      '<div class="item__panel" id="' + esc(pid) + '"' + (open ? '' : ' hidden') + '>' + (open ? panelHTML(item) : '') + '</div>' +
    '</li>';
  }

  function render() {
    var d = state.data, u = t(), c = d.cafe;

    // Static strings
    document.title = u.title;
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      el.textContent = k === 'cafeName' ? f(c, 'name') : u[k];
    });
    document.querySelectorAll('[data-i18n-label]').forEach(function (el) {
      var k = el.getAttribute('data-i18n-label');
      el.setAttribute('aria-label', k === 'home' ? u.home : u[k]);
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {
      el.setAttribute('placeholder', u[el.getAttribute('data-i18n-placeholder')]);
    });
    els.langToggle.textContent = u.langBtn;
    els.langToggle.setAttribute('aria-label', u.langSwitch);
    els.langToggle.setAttribute('lang', state.lang === 'ar' ? 'en' : 'ar');

    // Hero
    if (c.hero_image && els.heroImg.getAttribute('src') !== c.hero_image) els.heroImg.src = c.hero_image;
    els.heroImg.alt = f(c, 'hero_alt');
    els.heroTagline.textContent = f(c, 'tagline');
    renderHours();

    // Chips
    els.chips.innerHTML = d.categories.map(function (cat) {
      return '<a class="chip" href="#cat-' + esc(cat.id) + '" data-cat="' + esc(cat.id) + '"' +
        (state.activeCat === cat.id ? ' aria-current="true"' : '') + '>' + esc(f(cat, 'name')) + '</a>';
    }).join('');

    // Picks: every item with signature: true and an image, in menu order.
    var picks = [];
    d.categories.forEach(function (cat) {
      cat.items.forEach(function (it) { if (it.signature && it.image) picks.push(it); });
    });
    $('picks').hidden = picks.length === 0;
    els.picksRow.innerHTML = picks.map(function (it) {
      return '<button class="pick" type="button" data-target="' + esc(it.id) + '">' +
        '<img class="pick__img" src="' + esc(it.image) + '" alt="" width="480" height="480" loading="lazy" decoding="async">' +
        '<span class="pick__name">' + esc(f(it, 'name')) + '</span>' +
        '<span class="pick__meta"><span class="pick__price">' + priceHTML(it) + '</span><span class="pick__cal">' + calHTML(it) + '</span></span>' +
      '</button>';
    }).join('');

    // Categories
    var html = d.categories.map(function (cat) {
      return '<section class="category" id="cat-' + esc(cat.id) + '" data-cat="' + esc(cat.id) + '" aria-labelledby="h-' + esc(cat.id) + '">' +
        '<h2 class="section-title" id="h-' + esc(cat.id) + '">' + esc(f(cat, 'name')) + '</h2>' +
        '<ul class="items">' + cat.items.map(itemHTML).join('') + '</ul>' +
      '</section>';
    }).join('');
    els.menu.querySelectorAll('.category').forEach(function (n) { n.remove(); });
    els.status.insertAdjacentHTML('beforebegin', html);

    // Footer links: a link only appears when its value is filled in menu.json.
    var links = [];
    if (c.maps_url) links.push('<a class="btn" href="' + esc(c.maps_url) + '" target="_blank" rel="noopener">' + ICONS.pin + u.maps + '</a>');
    if (c.whatsapp) links.push('<a class="btn" href="https://wa.me/' + esc(String(c.whatsapp).replace(/\D/g, '')) + '" target="_blank" rel="noopener">' + ICONS.chat + u.whatsapp + '</a>');
    if (c.instagram) links.push('<a class="btn" href="' + esc(/^https?:/.test(c.instagram) ? c.instagram : 'https://instagram.com/' + c.instagram.replace(/^@/, '')) + '" target="_blank" rel="noopener">' + ICONS.camera + u.instagram + '</a>');
    els.footerLinks.innerHTML = links.join('');

    if (state.query) applySearch();
    observeSections();
  }

  /* ---------- Expand / collapse (one open at a time) ---------- */

  function findItem(id) {
    for (var i = 0; i < state.data.categories.length; i++) {
      var items = state.data.categories[i].items;
      for (var j = 0; j < items.length; j++) if (items[j].id === id) return items[j];
    }
    return null;
  }

  function setOpen(li, open) {
    var btn = li.querySelector('.item__btn'), panel = li.querySelector('.item__panel');
    li.classList.toggle('is-open', open);
    btn.setAttribute('aria-expanded', String(open));
    if (open) panel.innerHTML = panelHTML(findItem(li.getAttribute('data-id')));
    panel.hidden = !open;
  }

  function toggleItem(li) {
    var id = li.getAttribute('data-id');
    var prev = state.openId && document.getElementById('item-' + state.openId);
    if (prev && prev !== li) setOpen(prev, false);
    var open = state.openId !== id;
    setOpen(li, open);
    state.openId = open ? id : null;
  }

  /* ---------- Active chip while scrolling ---------- */

  var observer = null, visible = {};

  function setActiveChip(id, scrollChip) {
    if (state.activeCat === id && !scrollChip) return;
    state.activeCat = id;
    var active = null;
    els.chips.querySelectorAll('.chip').forEach(function (c) {
      var on = c.getAttribute('data-cat') === id;
      if (on) { c.setAttribute('aria-current', 'true'); active = c; } else c.removeAttribute('aria-current');
    });
    if (active) {
      // Centre the chip inside the strip without touching the page's vertical scroll.
      var cr = els.chips.getBoundingClientRect(), ar = active.getBoundingClientRect();
      var delta = (ar.left + ar.width / 2) - (cr.left + cr.width / 2);
      if (Math.abs(delta) > 4) els.chips.scrollBy({ left: delta, behavior: reduceMotion() ? 'auto' : 'smooth' });
    }
  }

  function observeSections() {
    if (!('IntersectionObserver' in window)) return;
    if (observer) observer.disconnect();
    visible = {};
    var top = els.chips.getBoundingClientRect().bottom || 104;
    // A section counts as "current" while it crosses a thin band just under the sticky header.
    observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { visible[e.target.getAttribute('data-cat')] = e.isIntersecting; });
      if (state.lockObserver) return;
      var current = null;
      els.menu.querySelectorAll('.category').forEach(function (s) {
        if (!current && visible[s.getAttribute('data-cat')]) current = s.getAttribute('data-cat');
      });
      if (current) setActiveChip(current);
    }, { rootMargin: '-' + Math.round(top + 1) + 'px 0px -55% 0px', threshold: 0 });
    els.menu.querySelectorAll('.category').forEach(function (s) { observer.observe(s); });
  }

  function reduceMotion() {
    return window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  function scrollToEl(el) {
    state.lockObserver = true;
    el.scrollIntoView({ behavior: reduceMotion() ? 'auto' : 'smooth', block: 'start' });
    var release = function () { state.lockObserver = false; window.removeEventListener('scrollend', release); };
    if ('onscrollend' in window) window.addEventListener('scrollend', release);
    setTimeout(release, 900);
  }

  /* ---------- Search ---------- */

  // Arabic-aware normalisation: drop diacritics and tatweel, fold alef/yaa/taa marbuta variants.
  function norm(s) {
    return String(s).toLowerCase()
      .replace(/[ً-ٰٟـ]/g, '')
      .replace(/[إأآٱ]/g, 'ا')
      .replace(/ى/g, 'ي')
      .replace(/ة/g, 'ه')
      .replace(/ؤ/g, 'و')
      .replace(/ئ/g, 'ي')
      .replace(/[^\p{L}\p{N}\s]/gu, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  function applySearch() {
    var q = norm(state.query), u = t(), count = 0;
    document.body.classList.toggle('searching', !!q);
    state.data.categories.forEach(function (cat) {
      var section = document.getElementById('cat-' + cat.id), any = false;
      cat.items.forEach(function (it) {
        var hay = norm(it.name_ar + ' ' + it.name_en);
        var match = !q || q.split(' ').every(function (w) { return hay.indexOf(w) !== -1; });
        var li = document.getElementById('item-' + it.id);
        if (li) li.hidden = !match;
        if (match) { any = true; count++; }
      });
      if (section) section.hidden = !any;
    });
    els.status.textContent = !q ? '' : count === 0 ? u.noResults + ' "' + state.query.trim() + '"' : '';
    if (q) els.status.setAttribute('aria-label', u.results(count)); else els.status.removeAttribute('aria-label');
  }

  function openSearch() {
    els.searchBar.hidden = false;
    els.searchToggle.setAttribute('aria-expanded', 'true');
    els.searchInput.focus();
  }

  function closeSearch() {
    els.searchBar.hidden = true;
    els.searchToggle.setAttribute('aria-expanded', 'false');
    els.searchInput.value = '';
    state.query = '';
    applySearch();
    els.searchToggle.focus();
  }

  /* ---------- Language ---------- */

  function setLang(lang) {
    state.lang = lang;
    var root = document.documentElement;
    root.lang = lang;
    root.dir = lang === 'ar' ? 'rtl' : 'ltr';
    try { localStorage.setItem(LANG_KEY, lang); } catch (e) {}
    render();
  }

  /* ---------- Events ---------- */

  function bind() {
    els.langToggle.addEventListener('click', function () { setLang(state.lang === 'ar' ? 'en' : 'ar'); });

    els.searchToggle.addEventListener('click', function () {
      if (els.searchBar.hidden) openSearch(); else closeSearch();
    });
    els.searchClose.addEventListener('click', closeSearch);
    els.searchInput.addEventListener('input', function () {
      state.query = els.searchInput.value;
      applySearch();
      var first = document.querySelector('.category:not([hidden])');
      if (state.query && first) window.scrollTo({ top: 0 });
    });
    els.searchInput.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeSearch();
      if (e.key === 'Enter') els.searchInput.blur();
    });

    els.chips.addEventListener('click', function (e) {
      var chip = e.target.closest('.chip');
      if (!chip) return;
      e.preventDefault();
      var id = chip.getAttribute('data-cat');
      setActiveChip(id, true);
      scrollToEl(document.getElementById('cat-' + id));
      history.replaceState(null, '', '#cat-' + id);
    });

    els.menu.addEventListener('click', function (e) {
      var btn = e.target.closest('.item__btn');
      if (btn) toggleItem(btn.closest('.item'));
    });

    els.picksRow.addEventListener('click', function (e) {
      var card = e.target.closest('.pick');
      if (!card) return;
      var li = document.getElementById('item-' + card.getAttribute('data-target'));
      if (!li) return;
      if (state.openId !== li.getAttribute('data-id')) toggleItem(li);
      scrollToEl(li);
      li.classList.remove('is-flash'); void li.offsetWidth; li.classList.add('is-flash');
      li.querySelector('.item__btn').focus({ preventScroll: true });
    });

    // Header height changes when search opens; keep the observer band right.
    window.addEventListener('resize', observeSections);
    // Refresh "open now" once a minute.
    setInterval(renderHours, 60000);
  }

  /* ---------- Boot ---------- */

  fetch('menu.json')
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (data) {
      state.data = data;
      render();
      bind();
      document.getElementById('footer').hidden = false;
      var hash = location.hash.replace('#', '');
      if (hash.indexOf('cat-') === 0 && document.getElementById(hash)) document.getElementById(hash).scrollIntoView();
    })
    .catch(function (err) {
      els.status.textContent = t().loadError;
      if (window.console) console.warn('menu.json:', err);
    });
})();
