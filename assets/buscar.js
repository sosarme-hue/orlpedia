/* Orlpedia · buscador: resultados al teclear 3 letras, varias palabras clave, siglas y sinónimos, tolerante a acentos y erratas. */
(function () {
  "use strict";
  var me = document.currentScript || document.querySelector('script[src*="assets/buscar.js"]');
  var ROOT = me.getAttribute("src").replace(/assets\/buscar\.js.*$/, "");
  var LANG = (document.documentElement.lang || "es").slice(0, 2) === "en" ? "en" : "es";
  var ES = LANG === "es";
  var BASE = ROOT + (ES ? "" : "en/");
  var PAGE = BASE + (ES ? "buscar/" : "search/");
  var PRE = location.protocol === "file:" ? "index.html" : "";
  var TX = ES
    ? { ph: "Buscar un síntoma, una enfermedad o un tratamiento…", btn: "Buscar", open: "Buscar en Orlpedia", none: "Sin resultados. Prueba con otra palabra o una sigla (VPPB, OMA, HINTS, CPAP…).", more: "Ver todos los resultados", partial: "Ninguna página contiene todas las palabras. Resultados que contienen alguna:", hint: "Escribe al menos 3 letras", n: function (n) { return n === 1 ? "1 resultado" : n + " resultados"; }, close: "Cerrar" }
    : { ph: "Search for a symptom, condition or treatment…", btn: "Search", open: "Search Orlpedia", none: "No results. Try another word or an abbreviation (BPPV, AOM, HINTS, CPAP…).", more: "See all results", partial: "No page contains every word. Results containing some of them:", hint: "Type at least 3 letters", n: function (n) { return n === 1 ? "1 result" : n + " results"; }, close: "Close" };

  // Siglas y palabras de la calle -> términos que aparecen en las fichas
  var SYN = {
    orl: "otorrinolaringologia|orl|ent", ent: "ent|otolaryngology|orl", otorrino: "otorrinolaringologia|otorrinolaringologo|ent",
    vppb: "vertigo posicional paroxistico benigno|vppb|bppv", bppv: "benign paroxysmal positional vertigo|bppv|vppb", cristales: "vertigo posicional|otolitos|bppv", otolitos: "otolitos|vertigo posicional|otoliths",
    oma: "otitis media aguda|oma|aom", aom: "acute otitis media|aom|oma", ome: "otitis media con derrame|otitis media with effusion", cae: "conducto auditivo externo|ear canal",
    hints: "hints|vertigo agudo|ictus", vhit: "video head impulse|vhit", vemp: "potenciales vestibulares|vemp", vng: "videonistagmografia|vng", peat: "potenciales evocados auditivos|abr|peat", abr: "auditory brainstem|abr|peat",
    oea: "otoemisiones|oea|oae", oae: "otoacoustic emissions|oae|oea", fees: "evaluacion endoscopica de la deglucion|fees", tc: "tomografia|tc|ct", rm: "resonancia|rm|mri", mri: "mri|magnetic resonance|resonancia",
    paaf: "puncion aspiracion con aguja fina|paaf|fna", fna: "fine needle|fna|paaf", saos: "apnea obstructiva del sueno|saos|osa", saho: "apnea obstructiva del sueno|saos|osa", osa: "obstructive sleep apnoea|osa|apnea", apnea: "apnea|apnoea|ronquido",
    cpap: "cpap|presion positiva", dise: "somnoendoscopia|dise", vph: "vph|virus del papiloma|hpv", hpv: "hpv|papillomavirus|vph", ige: "alergia|ige|allergy", erea: "enfermedad respiratoria exacerbada por aine|erea|n-erd",
    epos: "epos|rinosinusitis", aria: "aria|rinitis alergica", seorl: "seorl|sociedad espanola de otorrinolaringologia", codepeh: "codepeh|cribado auditivo neonatal", oms: "organizacion mundial de la salud|oms|who", who: "world health organization|oms|who",
    otof: "otof|otoferlina|terapia genica", sordera: "sordera|hipoacusia|perdida auditiva|hearing loss", sordo: "sordera|hipoacusia|sordo|deaf", oigo: "oir menos|hipoacusia|hearing", deafness: "deafness|hearing loss|sordera",
    acufeno: "acufenos|tinnitus|pitidos", acufenos: "acufenos|tinnitus|pitidos|zumbidos", pitidos: "pitidos|acufenos|tinnitus", zumbidos: "zumbidos|acufenos|tinnitus", tinnitus: "tinnitus|acufenos", ringing: "ringing|tinnitus|acufenos",
    mareo: "mareo|vertigo|dizziness", vertigo: "vertigo|mareo", dizziness: "dizziness|vertigo|mareo", meniere: "meniere|ménière", tapon: "tapon de cerumen|cera|earwax", cera: "cerumen|tapon|earwax", earwax: "earwax|cerumen|tapon",
    bastoncillos: "bastoncillos|higiene del oido|cotton buds", audifono: "audifonos|hearing aids", audifonos: "audifonos|hearing aids", implante: "implante coclear|implantes|implant", coclear: "implante coclear|coclea|cochlear",
    drenajes: "tubos de ventilacion|drenajes transtimpanicos|grommets", diabolos: "tubos de ventilacion|drenajes|grommets", grommets: "grommets|ventilation tubes|drenajes",
    moco: "moqueo|rinitis|rinorrea", mocos: "moqueo|rinitis|rinorrea", sinusitis: "rinosinusitis|sinusitis", polipos: "polipos nasales|poliposis|nasal polyps", tabique: "tabique|septo|septoplastia|septum", cornetes: "cornetes|turbinates",
    olfato: "olfato|anosmia|smell", anosmia: "anosmia|perdida de olfato|smell", epistaxis: "epistaxis|sangrado por la nariz|nosebleed", sangra: "sangrado por la nariz|epistaxis", nosebleed: "nosebleed|epistaxis",
    anginas: "amigdalitis|faringoamigdalitis|anginas|tonsillitis", amigdalas: "amigdalas|amigdalitis|amigdalectomia|tonsils", vegetaciones: "vegetaciones|adenoides|adenoidectomia|adenoids", adenoides: "adenoides|vegetaciones|adenoids",
    ronquera: "ronquera|disfonia|hoarseness", afonia: "afonia|disfonia|ronquera", disfonia: "disfonia|ronquera|hoarseness", nodulos: "nodulos vocales|cuerdas vocales", cuerdas: "cuerdas vocales|pliegues vocales|vocal folds",
    tragar: "dificultad para tragar|disfagia|deglucion|swallowing", disfagia: "disfagia|deglucion|dysphagia", bulto: "bulto en el cuello|masa cervical|lump", ganglios: "ganglios|adenopatias|lymph nodes",
    ronquido: "ronquido|apnea|snoring", roncar: "ronquido|apnea|snoring", snoring: "snoring|ronquido|apnoea", pila: "pila de boton|button battery", traqueotomia: "traqueotomia|traqueostomia|tracheostomy",
    bell: "paralisis de bell|paralisis facial|facial palsy", facial: "paralisis facial|nervio facial|facial", logopeda: "logopedia|logopeda|speech therapy", logopedia: "logopedia|speech and language therapy"
  };




  var norm = function (s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9ñ -]+/g, " "); };
  var STOP = { de: 1, la: 1, el: 1, los: 1, las: 1, y: 1, en: 1, por: 1, con: 1, del: 1, que: 1, una: 1, uno: 1, un: 1, al: 1, the: 1, of: 1, and: 1, in: 1, for: 1, with: 1, to: 1, a: 1, o: 1, or: 1, es: 1, mi: 1, my: 1, se: 1 };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };

  var IDX = null, loading = null;
  function load() {
    if (IDX) return Promise.resolve(IDX);
    if (loading) return loading;
    loading = fetch(ROOT + "assets/search-" + LANG + ".json").then(function (r) { return r.json(); }).then(function (j) {
      IDX = j.map(function (p) {
        return { p: p, t: norm(p.t), k: norm(p.k), h: norm(p.h), d: norm(p.d), n: norm(p.n), tw: norm(p.t + " " + (p.k || "")).split(/\s+/) };
      });
      return IDX;
    }).catch(function () { IDX = []; return IDX; });
    return loading;
  }

  function lev1(a, b) { // distancia de edición <= 1 (incluye transposición)
    if (a === b) return true;
    var la = a.length, lb = b.length;
    if (Math.abs(la - lb) > 1) return false;
    var i = 0; while (i < la && i < lb && a[i] === b[i]) i++;
    if (la === lb) return a.slice(i + 1) === b.slice(i + 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
    return la > lb ? a.slice(i + 1) === b.slice(i) : a.slice(i) === b.slice(i + 1);
  }
  function has(field, w) { // la palabra aparece al principio de alguna palabra del campo
    if (!field) return false;
    var i = field.indexOf(w);
    while (i >= 0) { if (i === 0 || field[i - 1] === " " || field[i - 1] === "-") return true; i = field.indexOf(w, i + 1); }
    return false;
  }
  function termScore(e, w) {
    var alts = [w];
    if (SYN[w]) alts = alts.concat(SYN[w].split("|").map(function (x) { return norm(x).trim(); }));
    var best = 0;
    alts.forEach(function (a) {
      if (!a) return;
      var s = 0;
      if (has(e.t, a)) s = e.t.indexOf(a) === 0 ? 14 : 10;
      else if (has(e.k, a)) s = 7;
      else if (has(e.h, a)) s = 5;
      else if (has(e.d, a)) s = 4;
      else if (has(e.n, a)) s = 2;
      else if (a.length >= 3 && e.n.indexOf(a) >= 0) s = 1;
      if (a !== w) s = s * 0.9;
      if (e.t === a) s = 16; // título exacto
      else if (a !== w && a.indexOf(" ") > 0 && e.t.indexOf(a) === 0) s = 15; // la sigla desarrollada abre el título: la ficha general va antes que sus subtipos
      if (s > best) best = s;
    });
    if (!best && w.length >= 5) { // erratas: una letra de más, de menos o cambiada en el título
      for (var i = 0; i < e.tw.length; i++) { var x = e.tw[i]; if (x.length >= 4 && (lev1(w, x) || (x.length > w.length && lev1(w, x.slice(0, w.length))))) { best = 6; break; } }
    }
    return best;
  }
  function search(q) {
    var words = norm(q).split(/\s+/).filter(function (w) { return w && !STOP[w]; });
    if (!words.length) return { hits: [], partial: false, words: [] };
    var all = [], some = [];
    IDX.forEach(function (e) {
      var tot = 0, n = 0;
      words.forEach(function (w) { var s = termScore(e, w); if (s) { tot += s; n++; } });
      if (!n) return;
      var phrase = words.length > 1 && e.t.indexOf(words.join(" ")) >= 0 ? 8 : 0;
      var r = { p: e.p, s: tot + phrase + (e.p.l ? -0.5 : 0) };
      if (n === words.length) all.push(r); else { r.s = r.s * n / words.length; some.push(r); }
    });
    var by = function (a, b) { return b.s - a.s; };
    if (all.length) return { hits: all.sort(by), partial: false, words: words };
    return { hits: some.sort(by), partial: some.length > 0, words: words };
  }
  function href(p) {
    if (/^https?:/.test(p.u)) return p.u;
    return (p.l ? ROOT : BASE) + p.u + PRE;
  }
  function mark(text, words) {
    var t = esc(text);
    words.forEach(function (w) {
      if (w.length < 2) return;
      var src = norm(text), out = "", last = 0, i = src.indexOf(w);
      if (i < 0) return;
      // marca sobre el texto original usando posiciones del texto normalizado (misma longitud letra a letra)
      t = esc(text); out = ""; last = 0;
      while (i >= 0) { out += esc(text.slice(last, i)) + "<mark>" + esc(text.slice(i, i + w.length)) + "</mark>"; last = i + w.length; i = src.indexOf(w, last); }
      t = out + esc(text.slice(last)); text = null;
    });
    return t;
  }
  function snippet(p, words) {
    var d = p.d || "";
    return d.length > 150 ? d.slice(0, 150).replace(/\s+\S*$/, "") + "…" : d;
  }
  function item(r, words, i) {
    var p = r.p;
    return '<a role="option" id="srch-o' + i + '" href="' + esc(href(p)) + '"' + (p.l ? ' hreflang="es"' : "") + '><span class="srch-k">' + esc((p.k || "").replace(/^Blog .*/, "Blog")) + (p.l ? " · ES" : "") + '</span><b>' + mark(p.t, words) + "</b><small>" + esc(snippet(p, words)) + "</small></a>";
  }

  // ---------- estilos ----------
  var css = ".srch-btn{display:inline-flex;align-items:center;gap:6px;font:inherit;font-size:14px;font-weight:600;border:1px solid var(--line,#d5dce6);background:var(--card,#fff);color:var(--ink,#283e3c);border-radius:20px;padding:6px 12px;cursor:pointer;white-space:nowrap;margin-left:auto}" +
    ".srch-btn svg{width:16px;height:16px}.srch-btn:hover,.srch-btn:focus-visible{border-color:#3f5a56;outline:none;box-shadow:0 0 0 3px rgba(23,102,95,.18)}" +
    ".srch-pop{position:absolute;left:0;right:0;top:100%;background:var(--card,#fff);border-bottom:1px solid var(--line,#d5dce6);box-shadow:0 14px 30px rgba(10,40,36,.14);z-index:60;padding:14px max(16px,env(safe-area-inset-right,0px)) 16px max(16px,env(safe-area-inset-left,0px))}" +
    ".srch-pop[hidden]{display:none}.srch-in{max-width:760px;margin:0 auto;position:relative}" +
    ".srch-row{display:flex;gap:8px}.srch-row input{flex:1;min-width:0;font:inherit;font-size:17px;padding:11px 14px;border:1.5px solid #3f5a56;border-radius:12px;background:var(--bg,#fff);color:var(--ink,#283e3c)}" +
    ".srch-row input:focus{outline:none;box-shadow:0 0 0 3px rgba(23,102,95,.2)}.srch-x{font:inherit;border:0;background:none;color:inherit;font-size:24px;line-height:1;padding:0 8px;cursor:pointer}" +
    ".srch-list{margin-top:8px;max-height:min(62vh,520px);overflow:auto;border-radius:12px}.srch-list a{display:block;padding:9px 12px;border-radius:10px;text-decoration:none;color:inherit}" +
    ".srch-list a:hover,.srch-list a.on{background:rgba(23,102,95,.09)}.srch-list b{display:block;font-size:15.5px}.srch-list small{display:block;font-size:13.5px;opacity:.78;line-height:1.4}" +
    ".srch-k{display:block;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#3f5a56;font-weight:700}.srch-list mark{background:#f3e3b5;color:inherit;border-radius:3px;padding:0 1px}" +
    ".srch-msg{padding:8px 12px;font-size:14px;opacity:.8}.srch-all{display:block;margin-top:6px;padding:9px 12px;font-weight:700;color:#3f5a56}" +
    ".srch-drop{position:absolute;left:0;right:0;top:calc(100% + 6px);background:var(--card,#fff);border:1px solid var(--line,#d5dce6);border-radius:14px;box-shadow:0 14px 30px rgba(10,40,36,.16);z-index:40;padding:6px;text-align:left}.srch-drop[hidden]{display:none}" +
    "@media (prefers-color-scheme:dark){.srch-list mark{background:#5a4a1e}.srch-k,.srch-all{color:#8fb6e0}}" +
    "@media (max-width:1240px){.srch-btn span{display:none}.srch-btn{padding:7px 9px}header.top .wrap{gap:8px}header.top .lang{padding:6px 10px}header.top .lang::before{display:none}}" +
    "@media (max-width:340px){header.top .brand{font-size:15px;gap:5px}header.top .brand svg,header.top .brand img{width:22px!important;height:22px!important}}" +
    "@media (max-width:360px){header.top .wrap{gap:5px}header.top .burger{padding-left:8px;padding-right:8px}.srch-btn{padding:6px 7px}}" +
    ".srch-page .srch-row{max-width:760px}.srch-page .srch-list{max-height:none}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  // ---------- motor de una caja de búsqueda ----------
  function attach(input, list, opts) {
    var cur = -1, timer = null;
    opts = opts || {};
    function render() {
      var v = input.value.trim();
      if (norm(v).replace(/\s/g, "").length < 3) {
        list.innerHTML = opts.hintAlways || v ? '<div class="srch-msg">' + TX.hint + "</div>" : "";
        list.hidden = !(opts.hintAlways || v); cur = -1; return;
      }
      load().then(function () {
        var r = search(v), max = opts.max || 8;
        var html = r.partial ? '<div class="srch-msg">' + TX.partial + "</div>" : "";
        if (!r.hits.length) html += '<div class="srch-msg">' + TX.none + "</div>";
        html += r.hits.slice(0, max).map(function (h, i) { return item(h, r.words, i); }).join("");
        if (r.hits.length > max && !opts.page) html += '<a class="srch-all" href="' + esc(PAGE + PRE + "?q=" + encodeURIComponent(v)) + '">' + TX.more + " (" + TX.n(r.hits.length) + ") →</a>";
        if (opts.page) html = '<div class="srch-msg">' + TX.n(r.hits.length) + "</div>" + html;
        list.innerHTML = html; list.hidden = false; cur = -1;
      });
    }
    input.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(render, 90); });
    input.addEventListener("focus", function () { if (input.value.trim()) render(); load(); });
    input.addEventListener("keydown", function (e) {
      var opts_ = list.querySelectorAll("a[href]");
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        if (!opts_.length) return; e.preventDefault();
        cur = (cur + (e.key === "ArrowDown" ? 1 : -1) + opts_.length) % opts_.length;
        opts_.forEach(function (a, i) { a.classList.toggle("on", i === cur); });
        opts_[cur].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter") {
        e.preventDefault();
        var v = input.value.trim();
        if (cur >= 0 && opts_[cur]) location.href = opts_[cur].href;
        else if (opts.page) render();
        else if (norm(v).replace(/\s/g, "").length >= 3) location.href = PAGE + PRE + "?q=" + encodeURIComponent(v);
      } else if (e.key === "Escape" && opts.onEsc) opts.onEsc();
    });
    return render;
  }

  // ---------- botón y panel en la cabecera de todas las páginas ----------
  var top = document.querySelector("header.top .wrap") || document.querySelector("header.top");
  if (top && !document.getElementById("hero-q")) { // en la portada ya está el buscador grande
    if (getComputedStyle(top).position === "static") top.style.position = "relative";
    var btn = document.createElement("button");
    btn.type = "button"; btn.className = "srch-btn"; btn.setAttribute("aria-label", TX.open); btn.setAttribute("aria-expanded", "false");
    btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><span>' + TX.btn + "</span>";
    var lang = top.querySelector(".lang, .lang-toggle, [data-lang-toggle]");
    if (lang) top.insertBefore(btn, lang); else top.appendChild(btn);
    var pop = document.createElement("div");
    pop.className = "srch-pop"; pop.hidden = true; pop.setAttribute("role", "search");
    pop.innerHTML = '<div class="srch-in"><div class="srch-row"><input type="text" inputmode="search" enterkeyhint="search" id="srch-top" autocomplete="off" spellcheck="false" aria-label="' + TX.open + '" placeholder="' + TX.ph + '" role="combobox" aria-controls="srch-top-list" aria-expanded="true"><button type="button" class="srch-x" aria-label="' + TX.close + '">×</button></div><div class="srch-list" id="srch-top-list" role="listbox" hidden></div></div>';
    top.appendChild(pop);
    var inp = pop.querySelector("input"), lst = pop.querySelector(".srch-list");
    var close = function () { pop.hidden = true; btn.setAttribute("aria-expanded", "false"); btn.focus(); };
    attach(inp, lst, { onEsc: close });
    btn.addEventListener("click", function () { var o = pop.hidden; pop.hidden = !o; btn.setAttribute("aria-expanded", String(o)); if (o) { inp.focus(); load(); } });
    pop.querySelector(".srch-x").addEventListener("click", close);
    document.addEventListener("click", function (e) { if (!pop.hidden && !pop.contains(e.target) && !btn.contains(e.target)) { pop.hidden = true; btn.setAttribute("aria-expanded", "false"); } });
    document.addEventListener("keydown", function (e) {
      if (e.key === "/" && !/input|textarea|select/i.test((document.activeElement || {}).tagName || "")) { e.preventDefault(); btn.click(); }
    });
  }

  // ---------- buscador grande de la portada ----------
  var hq = document.getElementById("hero-q");
  if (hq) {
    var form = hq.form || hq.parentNode;
    form.style.position = "relative";
    var drop = document.createElement("div");
    drop.className = "srch-drop srch-list"; drop.hidden = true; drop.setAttribute("role", "listbox");
    form.appendChild(drop);
    if (!hq.getAttribute("placeholder")) hq.setAttribute("placeholder", TX.ph);
    attach(hq, drop, { onEsc: function () { drop.hidden = true; } });
    document.addEventListener("click", function (e) { if (!form.contains(e.target)) drop.hidden = true; });
    form.addEventListener("submit", function (e) {
      e.preventDefault(); e.stopImmediatePropagation();
      var v = hq.value.trim(); if (norm(v).replace(/\s/g, "").length >= 3) location.href = PAGE + PRE + "?q=" + encodeURIComponent(v);
    }, true);
  }

  // ---------- página de resultados ----------
  var pg = document.getElementById("srch-page");
  if (pg) {
    pg.innerHTML = '<div class="srch-row"><input type="text" inputmode="search" enterkeyhint="search" id="srch-big" autocomplete="off" spellcheck="false" aria-label="' + TX.open + '" placeholder="' + TX.ph + '"></div><div class="srch-list" id="srch-big-list" role="listbox"></div>';
    var bi = pg.querySelector("input"), bl = pg.querySelector(".srch-list");
    var run = attach(bi, bl, { page: true, max: 60, hintAlways: true });
    var q0 = new URLSearchParams(location.search).get("q") || "";
    bi.value = q0; run(); bi.focus();
    bi.addEventListener("input", function () { try { history.replaceState(null, "", "?q=" + encodeURIComponent(bi.value.trim())); } catch (e) {} });
  }
})();
