#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build the modernised DSP Online Course from the original FrontPage/Flash site.
- converts ~80 Word/FrontPage tutorial pages into clean, responsive articles
- flattens all equation/figure images into modern/media/
- generates home / tutorial index / demos / exercises / links / contact per lang
- generates the root language chooser
Original files under ../eng ../slo ../mac are read-only; nothing there is touched.
"""
import os, re, glob, shutil, html
from html.parser import HTMLParser

# Hand-translated chapters that the original site never localised.
# TRANSLATIONS[lang][chapter] = {page_number: article_html}
try:
    from translations_slo import SIGNALI as _SLO_SIGNALI
except Exception:
    _SLO_SIGNALI = {}
TRANSLATIONS = {"slo": {"signali": _SLO_SIGNALI}}

ROOT   = os.path.dirname(os.path.abspath(__file__))      # .../modern
SRC    = os.path.dirname(ROOT)                            # .../webtool
MEDIA  = os.path.join(ROOT, "media")
EXDIR  = os.path.join(MEDIA, "exercises")

LANGS = {
    "eng": {"code": "en", "enc": "cp1252", "name": "English",   "native": "English"},
    "slo": {"code": "sl", "enc": "cp1250", "name": "Slovenian", "native": "Slovenščina"},
    "mac": {"code": "mk", "enc": "cp1251", "name": "Macedonian","native": "Македонски"},
}
ORDER = ["eng", "slo", "mac"]

# ---- UI strings ------------------------------------------------------------
NAV = {
    "home":      {"en": "Home",      "sl": "Domov",     "mk": "Дома"},
    "tutorial":  {"en": "Tutorial",  "sl": "Tečaji",    "mk": "Курс"},
    "demo":      {"en": "Demos",     "sl": "Demo",      "mk": "Демо"},
    "exercises": {"en": "Exercises", "sl": "Vaje",      "mk": "Задачи"},
    "links":     {"en": "Links",     "sl": "Povezave",  "mk": "Врски"},
    "contact":   {"en": "Contact",   "sl": "Kontakt",   "mk": "Контакт"},
}
UI = {
    "course":   {"en": "Digital Signal Processing", "sl": "Digitalno procesiranje signalov", "mk": "Дигитално процесирање сигнали"},
    "subtitle": {"en": "Blended learning system", "sl": "Kombiniran učni sistem", "mk": "Комбиниран систем на учење"},
    "welcome":  {"en": "Welcome", "sl": "Dobrodošli", "mk": "Добредојдовте"},
    "start":    {"en": "Start the tutorial", "sl": "Začni tečaj", "mk": "Започни го курсот"},
    "trydemos": {"en": "Try the interactive demos", "sl": "Interaktivne demonstracije", "mk": "Интерактивни демонстрации"},
    "chapters": {"en": "Chapters", "sl": "Poglavja", "mk": "Поглавја"},
    "prev":     {"en": "Previous", "sl": "Nazaj", "mk": "Претходно"},
    "next":     {"en": "Next", "sl": "Naprej", "mk": "Следно"},
    "solved":   {"en": "Solved problems", "sl": "Rešene naloge", "mk": "Решени задачи"},
    "exset":    {"en": "Exercises", "sl": "Vaje", "mk": "Задачи"},
    "ex_note":  {"en": "Exercise sets are provided as PDF (in English).",
                 "sl": "Naloge in vaje so na voljo v PDF (v angleškem jeziku).",
                 "mk": "Задачите се дадени како PDF (на англиски јазик)."},
    "demo_note":{"en": "These interactive tools replace the original Java/Flash demos and run in any modern browser — no plug-ins.",
                 "sl": "Ta interaktivna orodja nadomeščajo prvotne Java/Flash demonstracije in delujejo v vsakem sodobnem brskalniku — brez vtičnikov.",
                 "mk": "Овие интерактивни алатки ги заменуваат првобитните Java/Flash демонстрации и работат во секој модерен прелистувач — без додатоци."},
    "footer_partners": {"en": "A TEMPUS project of the Faculty of Electrical Engineering and Information Technologies, Skopje, with the Faculty of Electrical Engineering and Computer Science, Maribor.",
                        "sl": "Projekt TEMPUS Fakultete za elektrotehniko in informacijske tehnologije v Skopju s Fakulteto za elektrotehniko, računalništvo in informatiko v Mariboru.",
                        "mk": "TEMPUS проект на Факултетот за електротехника и информациски технологии во Скопје, со Факултетот за електротехника, сметачство и информатика во Марибор."},
    "chooselang": {"en": "Choose your language", "sl": "Izberite jezik", "mk": "Изберете јазик"},
}
HOME_TEXT = {
    "en": "This page provides access to tools, tutorials and problems for Digital Signal Processing courses at the Faculty of Electrical Engineering and Information Technologies in Skopje. The contents were implemented as part of the TEMPUS SCM Project SCM-C01A05-2005, "
          "“Initiation of a blended learning system”. The project developed web-based educational tools for visualization of basic concepts in a signal processing course, an on-line tutorial as well as examples and problems.",
    "sl": "Ta stran omogoča dostop do orodij, tečajev in nalog za predmete digitalne obdelave signalov na Fakulteti za elektrotehniko in informacijske tehnologije v Skopju. Vsebine so bile izdelane v okviru projekta TEMPUS SCM-C01A05-2005 »Uvedba kombiniranega učnega sistema«. Projekt je razvil spletna učna orodja za vizualizacijo osnovnih konceptov obdelave signalov, spletni tečaj ter primere in naloge.",
    "mk": "На оваа веб-страна се наоѓаат краток курс, решени задачи и задачи за вежбање, како и веб-базирани алатки за визуелизација на основните концепти кои се изучуваат во курсевите од областа Дигитално Процесирање на Сигнали на Факултетот за Електротехника и Информациски Технологии во Скопје.",
}

# ---- chapters --------------------------------------------------------------
CH_ORDER = ["signali", "z", "sistemi", "diskretizacija", "dft", "digitalnifiltri"]
CH_TITLE = {
    "signali":         {"en": "Signals", "sl": "Signali", "mk": "Сигнали"},
    "z":               {"en": "Z-Transform", "sl": "Z-transformacija", "mk": "Z Трансформација"},
    "sistemi":         {"en": "Discrete Systems", "sl": "Diskretni sistemi", "mk": "Дискретни системи"},
    "diskretizacija":  {"en": "Sampling", "sl": "Vzorčenje", "mk": "Дискретизација"},
    "dft":             {"en": "Discrete Fourier Transform", "sl": "Diskretna Fourierjeva transformacija", "mk": "Дискретна Фуриеова Трансформација"},
    "digitalnifiltri": {"en": "Digital Filters", "sl": "Digitalni filtri", "mk": "Дигитални филтри"},
}
CH_ICON = {"signali": "⌇", "z": "\U0001d4b5", "sistemi": "▤",
           "diskretizacija": "┆", "dft": "≈", "digitalnifiltri": "▽"}
CH_EX = {"signali": 1, "z": 2, "sistemi": 4, "diskretizacija": 5, "dft": 9, "digitalnifiltri": None}

# ---- demos -----------------------------------------------------------------
DEMOS = [
    ("convolution", {"en": "Convolution", "sl": "Konvolucija", "mk": "Конволуција"},
     {"en": "Slide and sum: watch y[n] = (x∗h)[n] build up sample by sample.",
      "sl": "Zamik in vsota: opazujte, kako nastaja y[n] = (x∗h)[n].",
      "mk": "Поместување и сума: гледајте како настанува y[n] = (x∗h)[n]."}),
    ("correlation", {"en": "Correlation", "sl": "Korelacija", "mk": "Корелација"},
     {"en": "Cross-correlation r_xy[ℓ] measures similarity as one signal slides over another.",
      "sl": "Navzkrižna korelacija r_xy[ℓ] meri podobnost dveh signalov.",
      "mk": "Крстена корелација r_xy[ℓ] ја мери сличноста."}),
    ("polezero", {"en": "Pole-Zero", "sl": "Pol-ničla", "mk": "Пол-Нула"},
     {"en": "Drag poles and zeros on the z-plane and see the frequency response update live.",
      "sl": "Povlecite pole in ničle po z-ravnini in opazujte frekvenčni odziv.",
      "mk": "Влечете полови и нули по z-рамнината."}),
    ("sampling", {"en": "Sampling", "sl": "Vzorčenje", "mk": "Дискретизација"},
     {"en": "Sample a sinusoid and see aliasing appear when you cross the Nyquist rate.",
      "sl": "Vzorčite sinusni signal in opazujte aliasing nad Nyquistovo mejo.",
      "mk": "Семплирајте синусоида и гледајте алијасинг."}),
    ("dft", {"en": "DFT Properties", "sl": "DFT lastnosti", "mk": "Својства на DFT"},
     {"en": "Compute the DFT of a sequence and explore magnitude, phase and the shift property.",
      "sl": "Izračunajte DFT zaporedja ter raziskujte amplitudo, fazo in zamik.",
      "mk": "Пресметајте DFT на секвенца."}),
    ("filter", {"en": "Filter Design", "sl": "Načrtovanje filtrov", "mk": "Дизајн на филтри"},
     {"en": "Design an FIR filter by the window method and inspect its impulse and frequency response.",
      "sl": "Načrtujte FIR filter z metodo oken in opazujte odziva.",
      "mk": "Дизајнирајте FIR филтер со метода на прозорци."}),
]

# ---- links (external, curated) --------------------------------------------
LINKS = [
    ("DSP Guide — free online textbook", "https://www.dspguide.com/"),
    ("MIT OCW — Signals & Systems", "https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/"),
    ("Wikipedia — Digital signal processing", "https://en.wikipedia.org/wiki/Digital_signal_processing"),
    ("Faculty of Electrical Engineering & IT, Skopje (FEIT)", "https://www.feit.ukim.edu.mk/en/"),
    ("Faculty of Electrical Engineering & Computer Science, Maribor (FERI)", "https://feri.um.si/en/"),
]

# =========================================================================
#  TEMPLATE
# =========================================================================
def head(lang, title, depth):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="{LANGS[lang]['code']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · DSP Online Course</title>
<link rel="stylesheet" href="{up}assets/css/site.css">
</head>
<body>"""

def header(lang, active, depth):
    up = "../" * depth
    code = LANGS[lang]["code"]
    links = ""
    for key in ["home", "tutorial", "demo", "exercises", "links", "contact"]:
        href = "index.html" if key == "home" else key + ".html"
        cls = ' class="active"' if key == active else ""
        links += f'<a href="{href}"{cls}>{html.escape(NAV[key][code])}</a>\n'
    # language switch: same section across languages where sensible -> go to that lang home
    langsw = ""
    for l in ORDER:
        cls = ' class="active"' if l == lang else ""
        abbr = {"eng": "EN", "slo": "SL", "mac": "MK"}[l]
        langsw += f'<a href="{up}{l}/index.html"{cls} title="{LANGS[l]["native"]}">{abbr}</a>\n'
    return f"""
<header class="site-header">
  <nav class="nav">
    <a class="brand" href="index.html">
      <span class="mark">∿</span>
      <span class="brand-txt">DSP<small>{html.escape(UI['course'][code])}</small></span>
    </a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false"><span></span></button>
    <div class="nav-links">
      {links}
    </div>
    <div class="nav-tools">
      <div class="lang-switch">{langsw}</div>
      <button class="icon-btn" data-theme-toggle aria-label="Toggle theme">\U0001F319</button>
    </div>
  </nav>
</header>
"""

def footer(lang, depth):
    up = "../" * depth
    code = LANGS[lang]["code"]
    return f"""
<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-cols">
      <div><strong>DSP Online Course</strong><br>{html.escape(UI['subtitle'][code])}</div>
      <div style="max-width:46ch">{html.escape(UI['footer_partners'][code])}</div>
    </div>
    <img src="{up}assets/img/tempus.gif" alt="TEMPUS">
  </div>
</footer>
<script src="{up}assets/js/site.js"></script>
</body>
</html>"""

def page(lang, active, title, body, depth=1, demo=False):
    up = "../" * depth
    scripts = f'<script src="{up}assets/js/demos.js"></script>' if demo else ""
    return head(lang, title, depth) + header(lang, active, depth) + body + \
        (scripts) + footer(lang, depth)

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# =========================================================================
#  TUTORIAL CONTENT EXTRACTION
# =========================================================================
class TdFinder(HTMLParser):
    """Capture raw inner-HTML of every <td>; caller picks the text-richest one."""
    def __init__(self, raw):
        super().__init__(convert_charrefs=False)
        self.raw = raw
        # offset map for line starts
        self.line_off = [0]
        for line in raw.split("\n"):
            self.line_off.append(self.line_off[-1] + len(line) + 1)
        self.stack = []
        self.cells = []
    def _off(self):
        line, col = self.getpos()
        return self.line_off[line - 1] + col
    def handle_starttag(self, tag, attrs):
        if tag == "td":
            start = self._off()
            gt = self.raw.find(">", start)
            self.stack.append(gt + 1)
    def handle_startendtag(self, tag, attrs):
        pass
    def handle_endtag(self, tag):
        if tag == "td" and self.stack:
            s = self.stack.pop()
            e = self._off()
            self.cells.append(self.raw[s:e])

def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)

NAV_IMG = re.compile(r"(submenu|menu|button|nazad|napred|pozadina|tempus|spacer|nabrojuvanje|bullet)", re.I)

KEEP = {"p", "br", "hr", "strong", "b", "em", "i", "u", "sub", "sup",
        "h3", "h4", "ul", "ol", "li", "table", "tr", "td", "th", "img", "a"}
UNWRAP = {"font", "span", "div", "center", "o:p", "st1:place", "st1:placename",
          "st1:placetype", "small", "big"}

class Cleaner(HTMLParser):
    """Re-emit whitelisted, de-FrontPaged HTML with images pointed at media/."""
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []
        self.a_depth_skip = 0   # skip internal-nav anchors but keep their text
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "img":
            src = d.get("src", "")
            base = os.path.basename(src.replace("\\", "/"))
            if not base or NAV_IMG.search(base):
                return
            base = resolve_media(base)
            alt = html.escape(d.get("alt", "") or "")
            self.out.append(f'<img class="eq" src="../media/{html.escape(base)}" alt="{alt}" loading="lazy">')
            return
        if tag == "a":
            href = d.get("href", "")
            if href.startswith("http"):
                self.out.append(f'<a href="{html.escape(href)}" target="_blank" rel="noopener">')
            else:
                self.a_depth_skip += 1   # drop internal/nav link, keep inner text
            return
        if tag in UNWRAP:
            return
        if tag in KEEP:
            attr = ""
            if tag == "td" and "colspan" in d: attr = f' colspan="{html.escape(d["colspan"])}"'
            self.out.append(f"<{tag}{attr}>")
    def handle_startendtag(self, tag, attrs):
        if tag == "img":
            self.handle_starttag(tag, attrs)
        elif tag in ("br", "hr"):
            self.out.append(f"<{tag}>")
    def handle_endtag(self, tag):
        if tag == "a":
            if self.a_depth_skip > 0:
                self.a_depth_skip -= 1
            else:
                self.out.append("</a>")
            return
        if tag in UNWRAP or tag == "img":
            return
        if tag in KEEP and tag not in ("br", "hr", "img"):
            self.out.append(f"</{tag}>")
    def handle_data(self, data):
        self.out.append(data)
    def handle_entityref(self, name):
        self.out.append(f"&{name};")
    def handle_charref(self, name):
        self.out.append(f"&#{name};")
    def result(self):
        s = "".join(self.out)
        s = re.sub(r"(&nbsp;\s*){3,}", " ", s)          # collapse spacer runs
        s = re.sub(r"<p>\s*(&nbsp;|\s)*</p>", "", s)      # empty paras
        s = re.sub(r"(\s*<br>\s*){3,}", "<br><br>", s)
        s = re.sub(r"[ \t]{2,}", " ", s)
        return s.strip()

def extract_article(path, enc):
    raw = open(path, encoding=enc, errors="replace").read()
    m = re.search(r"<body[^>]*>(.*)</body>", raw, re.S | re.I)
    body = m.group(1) if m else raw
    body = re.sub(r"<script.*?</script>", "", body, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", "", body, flags=re.S | re.I)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    tf = TdFinder(body)
    try:
        tf.feed(body)
    except Exception:
        pass
    cells = tf.cells
    if not cells:
        content = body
    else:
        # score a cell by its prose length PLUS its non-navigation images, so
        # image-only pages (e.g. the Digital Filters chapter) beat the nav cell.
        def cell_score(c):
            imgs = re.findall(r'<img[^>]+src="([^"]+)"', c, re.I)
            content_imgs = [s for s in imgs if not NAV_IMG.search(os.path.basename(s.replace("\\", "/")))]
            return len(strip_tags(c)) + 60 * len(content_imgs)
        content = max(cells, key=cell_score)
    cl = Cleaner()
    try:
        cl.feed(content)
    except Exception:
        pass
    return cl.result()

def chapter_of(fname):
    m = re.match(r"Tut_([a-z]+?)(\d+)_", fname, re.I)
    if not m:
        return None, 0
    return m.group(1).lower(), int(m.group(2))

# =========================================================================
#  MEDIA
# =========================================================================
MEDIA_INDEX = {}   # lower(basename) -> actual basename in media/

SKIP_DIR = re.compile(r"(_vti_cnf|_notes|probap|(^|/)modern($|/)|_old($|/)|_files_old)", re.I)

def copy_media():
    os.makedirs(MEDIA, exist_ok=True)
    os.makedirs(EXDIR, exist_ok=True)
    exts = (".gif", ".jpg", ".jpeg", ".png")
    count = 0
    roots = [os.path.join(SRC, x) for x in ("eng", "slo", "mac", "images")]
    roots.append(SRC)  # root-level images (logo, flags) — filtered later if nav
    seen = set()
    for root in roots:
        for dirpath, dirnames, filenames in os.walk(root):
            rel = os.path.relpath(dirpath, SRC)
            if SKIP_DIR.search(rel) or rel.split(os.sep)[0].endswith("_old"):
                dirnames[:] = []
                continue
            # don't descend into the generated modern tree or *_old dirs
            dirnames[:] = [d for d in dirnames if not d.endswith("_old")
                           and d not in ("_vti_cnf", "_notes", "probap")
                           and os.path.abspath(os.path.join(dirpath, d)) != ROOT]
            for fn in filenames:
                if not fn.lower().endswith(exts):
                    continue
                if fn in seen:
                    continue
                seen.add(fn)
                dst = os.path.join(MEDIA, fn)
                if not os.path.exists(dst):
                    shutil.copy2(os.path.join(dirpath, fn), dst); count += 1
    # exercise PDFs (English set, shared)
    exsrc = os.path.join(SRC, "eng", "exercises")
    for fn in os.listdir(exsrc):
        if fn.lower().endswith(".pdf"):
            shutil.copy2(os.path.join(exsrc, fn), os.path.join(EXDIR, fn))
    # build case-insensitive index
    MEDIA_INDEX.clear()
    for fn in os.listdir(MEDIA):
        if os.path.isfile(os.path.join(MEDIA, fn)):
            MEDIA_INDEX[fn.lower()] = fn
    return count

def resolve_media(base):
    """Return the real media filename for a referenced basename (case-insensitive)."""
    if base in MEDIA_INDEX.values():
        return base
    return MEDIA_INDEX.get(base.lower(), base)

# =========================================================================
#  PAGE BODIES
# =========================================================================
def crumbs(lang, items):
    code = LANGS[lang]["code"]
    parts = []
    for i, (label, href) in enumerate(items):
        if href:
            parts.append(f'<a href="{href}">{html.escape(label)}</a>')
        else:
            parts.append(html.escape(label))
    return '<div class="crumbs">' + '<span>/</span>'.join(parts) + '</div>'

def build_home(lang):
    code = LANGS[lang]["code"]
    cards = ""
    ic = {"tutorial": "\U0001F4D8", "demo": "\U0001F39B️", "exercises": "\U0001F4DD", "links": "\U0001F517"}
    desc = {
        "tutorial": {"en": "Six chapters from signals to digital filters.",
                     "sl": "Šest poglavij od signalov do digitalnih filtrov.",
                     "mk": "Шест поглавја од сигнали до филтри."},
        "demo": {"en": "Interactive tools — convolution, pole-zero, sampling and more.",
                 "sl": "Interaktivna orodja — konvolucija, pol-ničla, vzorčenje.",
                 "mk": "Интерактивни алатки."},
        "exercises": {"en": "Solved problems and exercises as PDF.",
                      "sl": "Rešene naloge in vaje v PDF.",
                      "mk": "Решени задачи и вежби."},
        "links": {"en": "Further reading and partner faculties.",
                  "sl": "Dodatno branje in partnerske fakultete.",
                  "mk": "Дополнително читање."},
    }
    for key in ["tutorial", "demo", "exercises", "links"]:
        href = key + ".html"
        cards += f"""<a class="card" href="{href}">
      <div class="ic">{ic[key]}</div>
      <h3>{html.escape(NAV[key][code])}</h3>
      <p>{html.escape(desc[key][code])}</p>
      <div class="go">{html.escape(NAV[key][code])} →</div>
    </a>"""
    body = f"""
<main class="container">
  <section class="hero">
    <div class="hero-inner">
      <div>
        <span class="eyebrow">{html.escape(UI['subtitle'][code])}</span>
        <h1>{html.escape(UI['course'][code])}</h1>
        <p>{html.escape(HOME_TEXT[code])}</p>
        <div class="hero-cta">
          <a class="go-primary" href="tutorial.html">{html.escape(UI['start'][code])}</a>
          <a class="go-ghost" href="demo.html">{html.escape(UI['trydemos'][code])}</a>
        </div>
      </div>
      <div class="hero-art">
        <svg viewBox="0 0 320 200" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
          <g stroke-width="2.5" fill="none" stroke-linecap="round">
            <path class="wave-sig" d="M10 100 Q 45 20 80 100 T 150 100 T 220 100 T 300 100" opacity=".9"/>
          </g>
          <g fill="#ffb454">
            {''.join(f'<circle cx="{10+ i*15}" cy="{100 - 55*__import__("math").sin(i*0.6)}" r="3.2"/>' for i in range(20))}
          </g>
          <g stroke="#ffffff" stroke-opacity=".25" stroke-width="1">
            {''.join(f'<line x1="{10+i*15}" y1="100" x2="{10+i*15}" y2="{100 - 55*__import__("math").sin(i*0.6)}"/>' for i in range(20))}
          </g>
        </svg>
      </div>
    </div>
  </section>
  <div class="card-grid">
    {cards}
  </div>
</main>
"""
    return page(lang, "home", UI["welcome"][code], body, 1)

def build_tutorial_index(lang, chapters):
    code = LANGS[lang]["code"]
    items = ""
    for i, ch in enumerate(CH_ORDER):
        if ch not in chapters:
            continue
        first = chapters[ch][0]["out"]
        n = len(chapters[ch])
        items += f"""<li><a href="{first}">
        <span class="n">{i+1}</span>
        <span class="t">{html.escape(CH_TITLE[ch][code])}</span>
        <span class="arw">{n} · →</span>
      </a></li>"""
    body = f"""
<main class="container narrow">
  {crumbs(lang, [(NAV['home'][code], 'index.html'), (NAV['tutorial'][code], None)])}
  <div class="page-head">
    <span class="eyebrow">{html.escape(NAV['tutorial'][code])}</span>
    <h1 class="page-title">{html.escape(UI['course'][code])}</h1>
    <hr class="rule">
  </div>
  <ul class="tut-list">
    {items}
  </ul>
</main>
"""
    return page(lang, "tutorial", NAV["tutorial"][code], body, 1)

def build_article(lang, chapters, ch, idx, flat, content):
    code = LANGS[lang]["code"]
    entry = chapters[ch][idx]
    # side nav = chapter list
    side = f'<h4>{html.escape(UI["chapters"][code])}</h4>'
    for c in CH_ORDER:
        if c not in chapters:
            continue
        cls = ' class="active"' if c == ch else ""
        side += f'<a href="{chapters[c][0]["out"]}"{cls}>{html.escape(CH_TITLE[c][code])}</a>'
    # pager across the flat sequence
    pos = flat.index(entry)
    prev_a = flat[pos - 1] if pos > 0 else None
    next_a = flat[pos + 1] if pos < len(flat) - 1 else None
    prev_html = (f'<a href="{prev_a["out"]}">← {html.escape(UI["prev"][code])}</a>'
                 if prev_a else f'<span class="disabled">← {html.escape(UI["prev"][code])}</span>')
    next_html = (f'<a href="{next_a["out"]}">{html.escape(UI["next"][code])} →</a>'
                 if next_a else f'<span class="disabled">{html.escape(UI["next"][code])} →</span>')
    # count within chapter
    pnum = idx + 1
    ptot = len(chapters[ch])
    body = f"""
<main class="container">
  {crumbs(lang, [(NAV['home'][code], 'index.html'), (NAV['tutorial'][code], 'tutorial.html'), (CH_TITLE[ch][code], None)])}
  <div class="tut-layout">
    <aside class="tut-side">{side}</aside>
    <div>
      <div class="page-head">
        <span class="eyebrow">{html.escape(CH_TITLE[ch][code])} · {pnum}/{ptot}</span>
        <h1 class="page-title">{html.escape(CH_TITLE[ch][code])}</h1>
      </div>
      <article class="tut-article">
        {content}
      </article>
      <div class="pager">{prev_html}{next_html}</div>
    </div>
  </div>
</main>
"""
    return page(lang, "tutorial", CH_TITLE[ch][code], body, 1)

def build_demos(lang):
    code = LANGS[lang]["code"]
    tabs = ""
    panels = ""
    for did, names, descs in DEMOS:
        tabs += f'<button data-tab="{did}">{html.escape(names[code])}</button>'
        panels += f"""<div class="demo-panel" data-tab-panel="{did}">
      <div class="demo-intro" style="margin:0 0 14px;color:var(--text-soft)">{html.escape(descs[code])}</div>
      <div data-demo="{did}"></div>
    </div>"""
    body = f"""
<main class="container">
  {crumbs(lang, [(NAV['home'][code], 'index.html'), (NAV['demo'][code], None)])}
  <div class="page-head">
    <span class="eyebrow">{html.escape(NAV['demo'][code])}</span>
    <h1 class="page-title">{html.escape(UI['trydemos'][code])}</h1>
    <hr class="rule">
  </div>
  <div class="notice"><span class="i">ℹ️</span><span>{html.escape(UI['demo_note'][code])}</span></div>
  <div class="demo-tabs" data-tabs>{tabs}</div>
  {panels}
</main>
"""
    return page(lang, "demo", NAV["demo"][code], body, 1, demo=True)

def build_exercises(lang):
    code = LANGS[lang]["code"]
    rows = ""
    for ch in CH_ORDER:
        num = CH_EX[ch]
        if num is None:
            continue
        solved = f"../media/exercises/solved{num}.pdf"
        exset = f"../media/exercises/exercises{num}.pdf"
        rows += f"""<div class="ex-row">
      <div class="ex-t">{html.escape(CH_TITLE[ch][code])}</div>
      <a class="pdf-btn solved" href="{solved}" target="_blank" rel="noopener">\U0001F4C4 {html.escape(UI['solved'][code])}</a>
      <a class="pdf-btn" href="{exset}" target="_blank" rel="noopener">✏️ {html.escape(UI['exset'][code])}</a>
    </div>"""
    body = f"""
<main class="container narrow">
  {crumbs(lang, [(NAV['home'][code], 'index.html'), (NAV['exercises'][code], None)])}
  <div class="page-head">
    <span class="eyebrow">{html.escape(NAV['exercises'][code])}</span>
    <h1 class="page-title">{html.escape(NAV['exercises'][code])}</h1>
    <hr class="rule">
  </div>
  <div class="notice"><span class="i">\U0001F4CE</span><span>{html.escape(UI['ex_note'][code])}</span></div>
  {rows}
</main>
"""
    return page(lang, "exercises", NAV["exercises"][code], body, 1)

def build_links(lang):
    code = LANGS[lang]["code"]
    rows = ""
    for label, href in LINKS:
        rows += f"""<a class="card" href="{href}" target="_blank" rel="noopener">
      <div class="ic">\U0001F517</div>
      <h3>{html.escape(label)}</h3>
      <p>{html.escape(href)}</p>
    </a>"""
    body = f"""
<main class="container">
  {crumbs(lang, [(NAV['home'][code], 'index.html'), (NAV['links'][code], None)])}
  <div class="page-head">
    <span class="eyebrow">{html.escape(NAV['links'][code])}</span>
    <h1 class="page-title">{html.escape(NAV['links'][code])}</h1>
    <hr class="rule">
  </div>
  <div class="card-grid">{rows}</div>
</main>
"""
    return page(lang, "links", NAV["links"][code], body, 1)

def build_contact(lang):
    code = LANGS[lang]["code"]
    body = f"""
<main class="container narrow">
  {crumbs(lang, [(NAV['home'][code], 'index.html'), (NAV['contact'][code], None)])}
  <div class="page-head">
    <span class="eyebrow">{html.escape(NAV['contact'][code])}</span>
    <h1 class="page-title">{html.escape(NAV['contact'][code])}</h1>
    <hr class="rule">
  </div>
  <div class="panel">
    <p><strong>Faculty of Electrical Engineering and Information Technologies (FEIT)</strong><br>
    Ss. Cyril and Methodius University in Skopje, North Macedonia<br>
    <a href="https://www.feit.ukim.edu.mk/en/" target="_blank" rel="noopener">feit.ukim.edu.mk</a></p>
    <p><strong>Faculty of Electrical Engineering and Computer Science (FERI)</strong><br>
    University of Maribor, Slovenia<br>
    <a href="https://feri.um.si/en/" target="_blank" rel="noopener">feri.um.si</a></p>
    <p style="color:var(--text-soft)">TEMPUS SCM Project SCM-C01A05-2005 — “Initiation of a blended learning system”.</p>
  </div>
</main>
"""
    return page(lang, "contact", NAV["contact"][code], body, 1)

def build_root_index():
    cards = ""
    flag = {"eng": "\U0001F1EC\U0001F1E7", "slo": "\U0001F1F8\U0001F1EE", "mac": "\U0001F1F2\U0001F1F0"}
    for l in ORDER:
        code = LANGS[l]["code"]
        cards += f"""<a class="card" href="{l}/index.html">
      <div class="ic">{flag[l]}</div>
      <h3>{html.escape(LANGS[l]['native'])}</h3>
      <p>{html.escape(UI['course'][code])}</p>
      <div class="go">{html.escape(UI['start'][code])} →</div>
    </a>"""
    body = f"""
<header class="site-header">
  <nav class="nav">
    <a class="brand" href="index.html"><span class="mark">∿</span><span class="brand-txt">DSP<small>Online Course</small></span></a>
    <div class="nav-tools" style="margin-left:auto">
      <button class="icon-btn" data-theme-toggle aria-label="Toggle theme">\U0001F319</button>
    </div>
  </nav>
</header>
<main class="container narrow" style="text-align:center">
  <section class="hero">
    <div class="hero-inner" style="grid-template-columns:1fr;text-align:center">
      <div>
        <span class="eyebrow">Blended learning system · Digital Signal Processing</span>
        <h1 style="margin-inline:auto">DSP Online Course</h1>
        <p style="margin-inline:auto">Faculty of Electrical Engineering and Information Technologies, Skopje · University of Maribor</p>
      </div>
    </div>
  </section>
  <h2 style="margin:6px 0 18px">\U0001F310 Choose your language · Izberite jezik · Изберете јазик</h2>
  <div class="card-grid" style="text-align:left">{cards}</div>
</main>
<footer class="site-footer"><div class="footer-inner">
  <div>DSP Online Course — modernised {2026}</div>
  <img src="assets/img/tempus.gif" alt="TEMPUS">
</div></footer>
<script src="assets/js/site.js"></script>
"""
    return ("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DSP Online Course</title>
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>""" + body + "</body></html>")

# =========================================================================
#  MAIN
# =========================================================================
def main():
    n = copy_media()
    print("media copied (new files):", n)
    for lang in ORDER:
        d = os.path.join(SRC, lang)
        enc = LANGS[lang]["enc"]
        # discover tutorial files
        files = [os.path.basename(p) for p in glob.glob(os.path.join(d, "Tut_*.htm"))
                 + glob.glob(os.path.join(d, "Tut_*.html"))]
        chapters = {}
        for fn in files:
            ch, num = chapter_of(fn)
            if not ch:
                continue
            out = f"t_{ch}{num}.html"
            chapters.setdefault(ch, []).append({"src": fn, "num": num, "out": out})
        # merge in hand-translated chapters missing from the original
        for ch, pages in TRANSLATIONS.get(lang, {}).items():
            existing = {e["num"]: e for e in chapters.get(ch, [])}
            merged = []
            for num, htmltext in sorted(pages.items()):
                e = existing.get(num, {"src": None, "num": num, "out": f"t_{ch}{num}.html"})
                e["trans"] = htmltext
                merged.append(e)
                existing.pop(num, None)
            merged.extend(existing.values())
            chapters[ch] = merged
        for ch in chapters:
            chapters[ch].sort(key=lambda e: e["num"])
        # flat ordered sequence
        flat = []
        for ch in CH_ORDER:
            if ch in chapters:
                flat.extend(chapters[ch])
        # write landing pages
        base = os.path.join(ROOT, lang)
        write(os.path.join(base, "index.html"), build_home(lang))
        write(os.path.join(base, "tutorial.html"), build_tutorial_index(lang, chapters))
        write(os.path.join(base, "demo.html"), build_demos(lang))
        write(os.path.join(base, "exercises.html"), build_exercises(lang))
        write(os.path.join(base, "links.html"), build_links(lang))
        write(os.path.join(base, "contact.html"), build_contact(lang))
        # write articles
        for ch in CH_ORDER:
            if ch not in chapters:
                continue
            for idx, entry in enumerate(chapters[ch]):
                if entry.get("trans"):
                    content = entry["trans"]
                else:
                    content = extract_article(os.path.join(d, entry["src"]), enc)
                visible = re.sub(r"\s+", " ", html.unescape(strip_tags(content))).strip()
                if len(visible) < 40 and "<img" not in content:
                    note = {
                        "en": ('Written material for this chapter is coming soon. In the meantime, '
                               'explore the interactive <a href="demo.html#filter">Filter&nbsp;Design</a> '
                               'demo and the <a href="exercises.html">exercises</a> for this topic.'),
                        "sl": ('Gradivo za to poglavje bo kmalu na voljo. Med tem si oglejte interaktivno '
                               'demonstracijo <a href="demo.html#filter">načrtovanja filtrov</a> in '
                               '<a href="exercises.html">vaje</a> za to temo.'),
                        "mk": ('Материјалот за ова поглавје наскоро ќе биде достапен. Во меѓувреме, '
                               'разгледајте ја интерактивната демонстрација за '
                               '<a href="demo.html#filter">дизајн на филтри</a> и '
                               '<a href="exercises.html">задачите</a> за оваа тема.'),
                    }[LANGS[lang]["code"]]
                    content = f'<div class="notice"><span class="i">✍️</span><span>{note}</span></div>'
                write(os.path.join(base, entry["out"]),
                      build_article(lang, chapters, ch, idx, flat, content))
        print(f"{lang}: {len(flat)} tutorial pages, chapters={list(chapters.keys())}")
    write(os.path.join(ROOT, "index.html"), build_root_index())
    print("done.")

if __name__ == "__main__":
    main()
