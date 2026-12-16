/* Nordic Hub: lists open events, builds the booking form (event + tickets per price group) and submits bookings. */
(function () {
  var API = (window.SITE && window.SITE.formEndpoint) || '';
  var en = (document.documentElement.lang || 'nb').indexOf('en') === 0;
  var MAX = 10;
  var T = en ? {
    event: 'Event', choose: 'Choose event', tickets: 'Tickets', total: 'Total',
    none: 'There are no events open for booking right now. Follow us on Instagram or contact us on +46 70 402 21 16, and we will let you know about the next one.',
    book: 'Book', soldout: 'Fully booked', left: function (n) { return 'Only ' + n + ' seats left'; },
    full: function (n) { return n > 0 ? 'Only ' + n + ' seats left for this event.' : 'This event is fully booked.'; },
    closed: 'Booking for this event has closed. Please refresh the page.',
    invalid: 'Please fill in your name, a valid email and your phone number, and choose at least one ticket.',
    pick: 'Please choose an event.', noTickets: 'Please choose at least one ticket.',
    max: 'Max ' + MAX + ' tickets per booking. Contact us for larger groups.',
    free: 'Free', perPerson: 'per person', from: 'from',
    error: 'Something went wrong. Please try again or contact us on +46 70 402 21 16.'
  } : {
    event: 'Arrangement', choose: 'Velg arrangement', tickets: 'Billetter', total: 'Totalt',
    none: 'Det er ingen åpne arrangementer å bestille akkurat nå. Følg oss på Instagram eller kontakt oss på +46 70 402 21 16, så sier vi fra om neste.',
    book: 'Bestill', soldout: 'Fullbooket', left: function (n) { return 'Bare ' + n + ' plasser igjen'; },
    full: function (n) { return n > 0 ? 'Bare ' + n + ' plasser igjen på dette arrangementet.' : 'Dette arrangementet er fullbooket.'; },
    closed: 'Bestillingen for dette arrangementet er stengt. Last inn siden på nytt.',
    invalid: 'Fyll inn navn, en gyldig e-postadresse og telefonnummer, og velg minst én billett.',
    pick: 'Velg et arrangement.', noTickets: 'Velg minst én billett.',
    max: 'Maks ' + MAX + ' billetter per bestilling. Kontakt oss for større grupper.',
    free: 'Gratis', perPerson: 'per person', from: 'fra',
    error: 'Noe gikk galt. Prøv igjen, eller kontakt oss på +46 70 402 21 16.'
  };
  var EVENTS = [], CUR = null, QTY = {};

  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function post(body) {
    return fetch(API, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json(); });
  }
  function maps(v) { return 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(v); }
  function money(n) { n = Number(n) || 0; return n ? n + ' €' : T.free; }
  function tiers(ev) {
    var t = (ev.tiers || []).filter(function (x) { return x && x.id; });
    return t.length ? t : [{ id: 'std', nb: 'Per person', en: 'Per person', noteNb: '', noteEn: '', price: Number(ev.price) || 0 }];
  }
  function tName(t) { return (en ? t.en : t.nb) || t.nb || t.en || ''; }
  function tNote(t) { return (en ? t.noteEn : t.noteNb) || t.noteNb || ''; }
  function evName(e) { return (en && e.nameEn) || e.name || ''; }
  function evDesc(e) { return (en && e.descEn) || e.desc || ''; }

  /* ---------- event list ---------- */
  function renderList() {
    var box = $('evlist'); if (!box) return;
    if (!EVENTS.length) { box.innerHTML = '<p class="evempty">' + esc(T.none) + '</p>'; return; }
    box.innerHTML = EVENTS.map(function (e) {
      var sold = e.seatsLeft === 0;
      var when = [e.date, e.time].filter(Boolean).join(' · ');
      var tl = tiers(e).map(function (t) {
        var note = tNote(t);
        return '<li><span>' + esc(tName(t)) + (note ? '<small>' + esc(note) + '</small>' : '') + '</span><b>' + esc(money(t.price)) + '</b></li>';
      }).join('');
      var left = sold ? T.soldout : (e.seatsLeft && e.seatsLeft <= 20 ? T.left(e.seatsLeft) : '');
      return '<article class="evcard' + (sold ? ' sold' : '') + '">' +
        (when ? '<p class="when">' + esc(when) + '</p>' : '') +
        '<h3>' + esc(evName(e)) + '</h3>' +
        (e.venue ? '<p class="where"><a href="' + maps(e.venue) + '" target="_blank" rel="noopener">' + esc(e.venue) + '</a></p>' : '') +
        (evDesc(e) ? '<p class="desc">' + esc(evDesc(e)) + '</p>' : '') +
        '<ul class="tiers">' + tl + '</ul>' +
        '<div class="foot"><span class="left">' + esc(left) + '</span>' +
        '<a class="cta" href="#book" data-book="' + esc(e.id) + '">' + esc(sold ? T.soldout : T.book) + '</a></div></article>';
    }).join('');
    box.addEventListener('click', function (ev) {
      var a = ev.target.closest('[data-book]'); if (!a) return;
      select(a.getAttribute('data-book'));
    });
  }

  /* ---------- booking form ---------- */
  function buildPick() {
    var box = $('evpick'); if (!box) return;
    if (!EVENTS.length) {
      var bk = $('book'); if (bk) bk.style.display = 'none';
      var st = $('sticky'); if (st) st.style.display = 'none';
      return;
    }
    if (EVENTS.length === 1) {
      var e = EVENTS[0];
      box.innerHTML = '<label>' + T.event + '</label><div class="evbox">' + esc(evName(e) + (e.date ? ' · ' + e.date : '')) +
        (e.seatsLeft === 0 ? ' · ' + T.soldout : '') + '</div>';
      select(e.id, true);
    } else {
      box.innerHTML = '<label for="eventId">' + T.event + '<span class="req" aria-hidden="true">*</span></label><select id="eventId" required><option value="">' + T.choose + '</option>' +
        EVENTS.map(function (e) {
          return '<option value="' + esc(e.id) + '"' + (e.seatsLeft === 0 ? ' disabled' : '') + '>' +
            esc(evName(e) + (e.date ? ' · ' + e.date : '')) + (e.seatsLeft === 0 ? ' (' + T.soldout + ')' : '') + '</option>';
        }).join('') + '</select>';
      $('eventId').addEventListener('change', function () { select(this.value, true); });
      renderTickets();
    }
  }
  function select(id, quiet) {
    var e = EVENTS.filter(function (x) { return x.id === id; })[0] || null;
    if (CUR !== e) QTY = {};
    CUR = e;
    var s = $('eventId'); if (s && s.value !== (id || '')) s.value = id || '';
    if (e && !quiet && tiers(e).length === 1 && !QTY[tiers(e)[0].id]) QTY[tiers(e)[0].id] = 1;
    renderTickets();
  }
  function count() { var n = 0; for (var k in QTY) n += QTY[k] || 0; return n; }
  function sum() {
    if (!CUR) return 0; var s = 0;
    tiers(CUR).forEach(function (t) { s += (QTY[t.id] || 0) * (Number(t.price) || 0); });
    return s;
  }
  function renderTickets() {
    var box = $('tickets'); if (!box) return;
    if (!CUR) { box.innerHTML = ''; return; }
    var list = tiers(CUR), n = count();
    var cap = CUR.seatsLeft == null || CUR.seatsLeft === '' ? MAX : Math.min(MAX, CUR.seatsLeft);
    box.innerHTML = '<label>' + T.tickets + '<span class="req" aria-hidden="true">*</span></label><div class="tk">' +
      list.map(function (t) {
        var q = QTY[t.id] || 0, note = tNote(t);
        return '<div class="t"><div><span class="nm">' + esc(tName(t)) + '</span>' +
          (note ? '<span class="nt">' + esc(note) + '</span>' : '') +
          '<span class="pr">' + esc(money(t.price)) + (Number(t.price) ? ' ' + T.perPerson : '') + '</span></div>' +
          '<div class="step"><button type="button" data-d="-1" data-t="' + esc(t.id) + '" aria-label="-"' + (q ? '' : ' disabled') + '>&minus;</button>' +
          '<output aria-live="polite">' + q + '</output>' +
          '<button type="button" data-d="1" data-t="' + esc(t.id) + '" aria-label="+"' + (n >= cap ? ' disabled' : '') + '>+</button></div></div>';
      }).join('') + '</div>' +
      '<div class="total"><span>' + n + ' × ' + T.tickets.toLowerCase() + '</span><b>' + sum() + ' €</b></div>' +
      (n >= MAX ? '<p class="agenote">' + esc(T.max) + '</p>' : '');
  }
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest && ev.target.closest('#tickets [data-d]'); if (!b) return;
    var id = b.getAttribute('data-t'), d = Number(b.getAttribute('data-d'));
    QTY[id] = Math.max(0, (QTY[id] || 0) + d);
    renderTickets();
  });

  /* direct booking link: ?event=EV-XXXX preselects the event and jumps to the form */
  function deepLink() {
    var m = /[?&]event=([^&#]+)/.exec(location.search); if (!m) return;
    var id = decodeURIComponent(m[1]);
    if (!EVENTS.some(function (e) { return e.id === id; })) return;
    select(id);
    var bk = $('book'); if (bk) setTimeout(function () { bk.scrollIntoView({ behavior: 'smooth' }); }, 150);
  }

  window.NH = {
    ready: !API ? Promise.resolve([]) : post({ action: 'publicEvents' }).then(function (j) {
      EVENTS = (j && j.ok && j.result) || [];
      renderList(); buildPick(); deepLink();
      return EVENTS;
    }).catch(function () { EVENTS = []; renderList(); buildPick(); return []; }),
    submit: function (d) {
      if (!CUR) return Promise.resolve({ ok: false, msg: EVENTS.length ? T.pick : T.none });
      var n = count();
      if (!n) return Promise.resolve({ ok: false, msg: T.noTickets });
      var tickets = {};
      tiers(CUR).forEach(function (t) { if (QTY[t.id]) tickets[t.id] = QTY[t.id]; });
      var body = { name: d.name, email: d.email, phone: d.phone, notes: d.notes || '', _gotcha: d._gotcha || '',
        eventId: CUR.id, lang: en ? 'en' : 'nb', guests: n, tickets: tickets };
      return post(body).then(function (j) {
        if (j && j.ok) return { ok: true };
        var e = j && j.error;
        return { ok: false, msg: e === 'full' ? T.full(j.seatsLeft) : e === 'closed' ? T.closed : e === 'invalid' ? T.invalid : T.error };
      }).catch(function () { return { ok: false, msg: T.error }; });
    }
  };
})();
