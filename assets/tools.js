// Free in-browser tools: extractive summarizer + word/character counter. Nothing is uploaded.
(function () {
  var LANG = document.documentElement.lang || 'en';
  var STOP = {
    en: 'a about above after again against all am an and any are as at be because been before being below between both but by can could did do does doing down during each few for from further had has have having he her here hers herself him himself his how i if in into is it its itself just me more most my myself no nor not now of off on once only or other our ours ourselves out over own same she should so some such than that the their theirs them themselves then there these they this those through to too under until up very was we were what when where which while who whom why will with would you your yours yourself yourselves also can may might must one two many much like get got make made new use used using said says need needs often even still really way ways thing things lot',
    de: 'aber alle allem allen aller alles als also am an ander andere anderem anderen anderer anderes auch auf aus bei bin bis bist da damit dann das dass dein deine dem den der des dich die dies diese diesem diesen dieser dieses dir doch dort du durch ein eine einem einen einer eines er es etwas euch euer für gegen hab habe haben hat hatte hier hin hinter ich ihm ihn ihr ihre im in indem ins ist jede jedem jeden jeder jedes jetzt kann kein keine können man manche mehr mein meine mich mir mit muss nach nicht nichts noch nun nur ob oder ohne sehr sein seine sich sie sind so solche soll sondern über um und uns unser unter viel vom von vor war waren warum was weil welche wenn wer werden wie wieder will wir wird wo zu zum zur zwischen dabei wenig wenige weniger immer oft schon etwa',
    es: 'a al algo algunas algunos ante antes como con contra cual cuando de del desde donde durante e el ella ellas ellos en entre era es esa esas ese eso esos esta estas este esto estos fue fueron ha han hasta hay la las le les lo los más me mi mis mucho muy nada ni no nos o otra otras otro otros para pero poco por porque que quien se ser si sin sobre son su sus también tan te tiene todo todos tu tus un una uno unos y ya yo',
    fr: 'a au aux avec ce ces cet cette comme dans de des du elle elles en est et été être eu il ils je la le les leur leurs lui ma mais me même mes moi mon ne nos notre nous on ont ou où par pas plus pour qu que qui sa se ses si son sont sur ta te tes toi ton tous tout très tu un une vos votre vous y',
    tr: 've veya ile de da bir bu şu o için gibi ama fakat çok daha en ki mi mı mu mü ne ya ise olan olarak olan kadar sonra önce her hem ben sen biz siz onlar bunu şunu onu bunun onun diye değil var yok ancak çünkü yani göre üzere tüm bütün',
    pt: 'a ao aos as à com como da das de dela dele do dos e é ela elas ele eles em entre era essa esse esta este eu foi há isso isto já la mais mas me mesmo meu minha muito na nas não no nos nós o os ou para pela pelo por que quando se sem ser seu seus sua suas também te tem um uma umas uns você',
    it: 'a al alla alle allo agli ai anche che chi ci come con da dal dalla dei del della delle dello di e è ed fra gli ha hanno i il in io la le lei lo loro lui ma mi molto ne nei nel nella non noi o per più può quale quando questa questo se si sono su sua sue suo tra tu un una uno vi voi',
    ja: 'これ それ あれ この その あの ここ そこ こと もの ため よう など から まで より および また なる ある いる する です ます でした ました ない'
  };
  var stop = new Set((STOP[LANG] || STOP.en).split(' ').concat(LANG === 'en' ? [] : STOP.en.split(' ')));
  var seg = function (text, g) {
    if (window.Intl && Intl.Segmenter) return Array.from(new Intl.Segmenter(LANG, { granularity: g }).segment(text));
    if (g === 'sentence') return (text.match(/[^.!?。！？]+[.!?。！？]*\s*/g) || []).map(function (s) { return { segment: s }; });
    return (text.match(/[\p{L}\p{N}'’-]+|\S/gu) || []).map(function (w) { return { segment: w, isWordLike: /[\p{L}\p{N}]/u.test(w) }; });
  };
  var words = function (t) { return seg(t, 'word').filter(function (w) { return w.isWordLike; }).map(function (w) { return w.segment.toLocaleLowerCase(LANG); }); };
  var useful = function (w) {
    if (stop.has(w) || /^\d+$/.test(w)) return false;
    return LANG === 'ja' ? (w.length >= 2 && !/^[぀-ゟ]+$/.test(w)) : w.length >= 3;
  };
  var sentences = function (t) {
    var out = [];
    t.split(/\n+/).forEach(function (para) {
      seg(para, 'sentence').forEach(function (s) { var x = s.segment.trim(); if (x) out.push(x); });
    });
    return out;
  };
  var esc = function (s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; };

  // ---------- summarizer ----------
  var sm = document.querySelector('[data-summ]');
  if (sm) {
    var D = JSON.parse(sm.querySelector('.summ-data').textContent);
    var ta = sm.querySelector('textarea'), out = sm.querySelector('[data-out]'), ratio = 0.35, lastText = '';
    sm.querySelectorAll('[data-len]').forEach(function (b) {
      b.addEventListener('click', function () {
        sm.querySelectorAll('[data-len]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        ratio = parseFloat(b.getAttribute('data-len'));
        if (!out.hidden) run();
      });
    });
    var run = function () {
      var text = ta.value.trim(), ss = sentences(text);
      out.hidden = false;
      if (ss.length < 3) { out.innerHTML = '<p>' + esc(D.empty) + '</p>'; return; }
      var tf = {}, max = 0;
      words(text).filter(useful).forEach(function (w) { tf[w] = (tf[w] || 0) + 1; if (tf[w] > max) max = tf[w]; });
      var scored = ss.map(function (s, i) {
        var ws = words(s), sc = 0;
        ws.forEach(function (w) { if (tf[w]) sc += tf[w] / max; });
        sc = ws.length ? sc / Math.pow(ws.length, 0.6) : 0;
        if (i === 0) sc *= 1.25;
        return { i: i, s: s, sc: sc };
      });
      var k = Math.max(1, Math.min(ss.length - 1, Math.round(ss.length * ratio)));
      var pick = scored.slice().sort(function (a, b) { return b.sc - a.sc; }).slice(0, k).sort(function (a, b) { return a.i - b.i; });
      var kws = Object.keys(tf).sort(function (a, b) { return tf[b] - tf[a] || b.length - a.length; }).slice(0, 7);
      var stats = D.stats.replace('{n}', k).replace('{total}', ss.length)
        .replace('{pct}', Math.round(100 * pick.reduce(function (n, p) { return n + p.s.length; }, 0) / text.length));
      lastText = pick.map(function (p) { return p.s; }).join(' ');
      out.innerHTML = '<h3>' + esc(D.result) + '</h3><ol>' + pick.map(function (p) { return '<li>' + esc(p.s) + '</li>'; }).join('') + '</ol>' +
        '<h3>' + esc(D.keywords) + '</h3><div class="kw">' + kws.map(function (w) { return '<span>' + esc(w) + '</span>'; }).join('') + '</div>' +
        '<p style="font-size:.85rem;color:var(--muted);margin-top:12px">' + esc(stats) + '</p>' +
        '<div class="summ-row"><button type="button" class="btn btn-ghost" data-copy>' + esc(D.copy) + '</button></div>';
      out.querySelector('[data-copy]').addEventListener('click', function (e) {
        if (navigator.clipboard) navigator.clipboard.writeText(lastText);
        e.target.textContent = D.copied;
      });
    };
    sm.querySelector('[data-go]').addEventListener('click', run);
    sm.querySelector('[data-sample]').addEventListener('click', function () { ta.value = D.sample; run(); });
    sm.querySelector('[data-clear]').addEventListener('click', function () { ta.value = ''; out.hidden = true; ta.focus(); });
  }

  // ---------- word counter ----------
  var wc = document.querySelector('[data-count]');
  if (wc) {
    var C = JSON.parse(wc.querySelector('.count-data').textContent), box = wc.querySelector('textarea');
    var fmtT = function (sec) {
      if (sec < 60) return Math.round(sec) + ' ' + C.seconds;
      var m = Math.floor(sec / 60), s = Math.round(sec % 60);
      return m + ' ' + C.minutes + (s ? ' ' + s + ' ' + C.seconds : '');
    };
    var upd = function () {
      var t = box.value, chars = Array.from(t).length, ns = Array.from(t.replace(/\s/g, '')).length;
      var w = LANG === 'ja' ? 0 : words(t).length;
      var sn = t.trim() ? sentences(t).length : 0;
      var pn = t.trim() ? t.split(/\n\s*\n/).filter(function (p) { return p.trim(); }).length : 0;
      var read = LANG === 'ja' ? ns / 500 * 60 : w / 238 * 60, speak = LANG === 'ja' ? ns / 300 * 60 : w / 150 * 60;
      var set = function (k, v) { wc.querySelector('[data-v="' + k + '"]').textContent = v; };
      set('words', LANG === 'ja' ? '–' : w.toLocaleString(LANG)); set('chars', chars.toLocaleString(LANG)); set('ns', ns.toLocaleString(LANG));
      set('sent', sn); set('para', pn); set('read', fmtT(read)); set('speak', fmtT(speak));
    };
    box.addEventListener('input', upd);
    upd();
  }
})();
