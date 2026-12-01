/* Isha Yoga West – site script. __DATA__ is filled in by gen.py */
(function () {
  var D = __DATA__;
  var today = new Date().toISOString().slice(0, 10);

  /* 1. hide programs whose end date has passed */
  document.querySelectorAll('[data-end]').forEach(function (el) {
    if (el.getAttribute('data-end') < today) el.remove();
  });
  document.querySelectorAll('[data-list]').forEach(function (list) {
    if (!list.querySelector('[data-end]')) {
      var e = document.getElementById(list.getAttribute('data-list'));
      if (e) e.hidden = false;
    }
  });

  /* 2. inquiry forms -> Google Sheet + WhatsApp */
  function centreBy(slug) { for (var i = 0; i < D.centres.length; i++) if (D.centres[i].s === slug) return D.centres[i]; return null; }
  document.querySelectorAll('form.iq').forEach(function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var phone = (f.phone.value || '').replace(/\D/g, '').slice(-10);
      if (phone.length !== 10) { f.phone.setCustomValidity('10 இலக்க கைபேசி எண்ணை உள்ளிடவும்'); f.phone.reportValidity(); f.phone.setCustomValidity(''); return; }
      var c = centreBy(f.centre.value) || { ta: f.centre.value, wa: D.wa };
      var fd = new FormData(f);
      fd.set('phone', phone);
      fd.set('centre_name', c.ta || '');
      fd.set('page', location.pathname);
      fd.set('time', new Date().toISOString());
      var box = f.closest('.inq');
      var done = function () {
        var msg = 'நமஸ்காரம். என் பெயர் ' + f.name.value + '. ' + (c.ta || '') + ' ஈஷா யோகா வகுப்பு பற்றி அறிய விரும்புகிறேன். என் எண்: ' + phone;
        var a = box.querySelector('.ok a.wa');
        if (a) a.href = 'https://wa.me/' + (c.wa || D.wa) + '?text=' + encodeURIComponent(msg);
        box.classList.add('sent');
        if (window.gtag) gtag('event', 'generate_lead', { method: 'form', centre: f.centre.value, found_us: (f.source && f.source.value) || '' });
      };
      if (D.endpoint) {
        fetch(D.endpoint, { method: 'POST', mode: 'no-cors', body: new URLSearchParams(fd) }).then(done, done);
      } else { done(); }
    });
  });

  /* 2b. contact popup: once, 30 seconds after arrival; not again for 3 days, never after a form was sent */
  var pop = document.getElementById('pop');
  var store = { get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
                set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  document.querySelectorAll('form.iq').forEach(function (f) { f.addEventListener('submit', function () { store.set('iyw_sent', '1'); }); });
  if (pop && pop.showModal) {
    var last = Number(store.get('iyw_pop') || 0);
    var due = !store.get('iyw_sent') && Date.now() - last > 3 * 864e5;
    var close = function () { pop.close(); };
    pop.addEventListener('click', function (e) { if (e.target === pop || e.target.hasAttribute('data-close')) close(); });
    if (due) setTimeout(function () {
      if (document.hidden || document.querySelector('dialog[open]')) return;
      var a = document.activeElement;
      if (a && /INPUT|SELECT|TEXTAREA/.test(a.tagName)) return;   // visitor is typing in a form already
      store.set('iyw_pop', String(Date.now()));
      pop.showModal();
      if (window.gtag) gtag('event', 'popup_shown');
    }, 30000);
  }

  /* 3. lead tracking for call / WhatsApp clicks */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a'); if (!a || !window.gtag) return;
    var h = a.getAttribute('href') || '';
    var t = h.indexOf('tel:') === 0 ? 'call' : h.indexOf('wa.me') > -1 ? 'whatsapp' : '';
    if (t) gtag('event', 'generate_lead', { method: t, link_url: h });
  });

  /* 4. search results page */
  var out = document.getElementById('results');
  if (!out) return;
  var q = (new URLSearchParams(location.search).get('q') || '').trim();
  var box = document.getElementById('sq'); if (box) box.value = q;
  var norm = function (s) { return (s || '').toLowerCase().replace(/[\s\-–.&]/g, ''); };
  var nq = norm(q);
  var progWords = ['இன்னர்', 'inner', 'ஈஷாயோகா', 'ishayoga', '7நாள்', '7day', 'ஷாம்பவி', 'shambhavi', 'வகுப்பு', 'class', 'program', 'யோகா', 'yoga'];
  var wantsProgram = progWords.some(function (w) { return nq.indexOf(norm(w)) > -1; });
  var stripped = q.toLowerCase().replace(/\b(in|near|at|the|classes|class|centre|center|program|programme|course|7 ?days?|foundation|meditation)\b/g, ' ');
  stripped = norm(stripped);
  progWords.concat(['ஈஷா', 'isha', 'மையம்', 'வகுப்புகள்', 'பயிற்சி', 'அருகில்', 'தியானம்', 'இன்ஜினியரிங்']).sort(function (a, b) { return b.length - a.length; }).forEach(function (w) { stripped = stripped.split(norm(w)).join(''); });
  var score = function (c) {
    if (!stripped) return 1;
    var m = function (arr) { return arr.map(norm).some(function (h) { return h && (h.indexOf(stripped) > -1 || (stripped.length > 2 && stripped.indexOf(h) > -1)); }); };
    if (m([c.ta, c.en, c.s].concat(c.al || []))) return 3;
    if (m(c.nr || [])) return 2;
    if (m([c.d, c.dta])) return 1;
    return 0;
  };
  var hits = D.centres.map(function (c) { return [score(c), c]; }).filter(function (x) { return x[0] > 0; })
    .sort(function (a, b) { return b[0] - a[0]; }).map(function (x) { return x[1]; });
  var progs = D.programs.filter(function (p) { return p.end >= today && hits.some(function (c) { return c.s === p.c; }); });
  var html = '';
  if (q) html += '<p>“<b>' + q.replace(/</g, '&lt;') + '</b>” – ' + hits.length + ' மையங்கள், ' + progs.length + ' வரவிருக்கும் வகுப்புகள்</p>';
  if (progs.length) {
    html += '<h2>வரவிருக்கும் வகுப்புகள்</h2><div class="rows">';
    progs.forEach(function (p) {
      var c = centreBy(p.c);
      html += '<a class="row" href="' + D.base + c.u + '"><span><b>' + p.t + ' · ' + c.ta + '</b><small>' + p.dates + (p.b ? ' · ' + p.b : '') + '</small></span><span class="pill o">விவரம் &amp; பதிவு</span></a>';
    });
    html += '</div>';
  } else if (wantsProgram) {
    html += '<div class="empty">இந்தப் பகுதியில் அடுத்த வகுப்பு தேதி இன்னும் அறிவிக்கப்படவில்லை. கீழே உள்ள மையத்தைத் தேர்ந்தெடுத்து உங்கள் பெயரைப் பதிவு செய்யுங்கள் – தேதி அறிவிக்கப்பட்டதும் அழைப்போம்.</div>';
  }
  html += '<h2 style="margin-top:28px">மையங்கள்</h2>';
  if (!hits.length) {
    html += '<div class="empty">“' + q.replace(/</g, '&lt;') + '” என்ற பெயரில் மையம் இல்லை. உங்கள் ஊருக்கு அருகிலுள்ள மையத்தை <a href="' + D.base + 'isha-yoga-centres/">மையங்கள் பட்டியலில்</a> பாருங்கள் அல்லது <a href="tel:+91' + D.phone + '">அழையுங்கள்</a>.</div>';
  } else {
    html += '<div class="rows">';
    hits.forEach(function (c) {
      html += '<a class="row" href="' + D.base + c.u + '"><span><b>' + c.ta + ' <span style="font-weight:400;color:#5A6B5C">· ' + c.en + '</span></b><small>' + (c.k === 'permanent' ? 'நிரந்தர ஈஷா யோகா மையம்' : 'அவ்வப்போது 7 நாள் வகுப்பு – மண்டபத்தில்') + ' · ' + c.dta + '</small></span><span class="pill ghost">பார்க்க</span></a>';
    });
    html += '</div>';
  }
  out.innerHTML = html;
})();
