"""Builds the animated SVG cards for the GitHub profile README.

Run: python render.py  ->  writes profile/cards/*.svg
Edit the DATA section below and run again to change the profile.
"""
import base64
from html import escape
from pathlib import Path

# ---------------- DATA (from CV) ----------------
NAME = "Munna Singh Rawat"
ROLES = ["Data Analyst", "Python · SQL · Excel", "Power BI · Tableau"]
TAGLINE = "Turning raw data into decisions"
FACTS = [("pin", "Lucknow, India"),
         ("bag", "Data Analyst @ Fortuna Retail Pvt. Ltd."),
         ("cap", "B.Voc. Software Development & E-Governance")]
NUMBERS = [("2023", "analyst since"), ("4+", "BI & viz tools"), ("1", "web app shipped"), ("2", "languages spoken")]
ABOUT = [
    ("role", '"Data Analyst"'),
    ("company", '"Fortuna Retail Private Limited"'),
    ("since", '"June 2023"'),
    ("code", '["Python", "SQL", "Excel"]'),
    ("bi", '["Power BI", "Tableau"]'),
    ("viz", '["Matplotlib", "Seaborn"]'),
    ("automates", '"data entry, product updates, inventory"'),
    ("languages", '["English", "Hindi"]'),
]
STACK = [
    ("Analysis", [("Python", "#3776AB"), ("SQL", "#4479A1"), ("Advanced Excel", "#217346")]),
    ("Visualization", [("Power BI", "#F2C811"), ("Tableau", "#E97627"), ("Matplotlib", "#4C9BE8"), ("Seaborn", "#6C8EBF")]),
    ("Build", [("ASP.NET MVC", "#7C5CFF"), ("Magento", "#EE672F")]),
    ("Design & Office", [("Photoshop", "#31A8FF"), ("MS Office", "#D83B01")]),
]
EXPERIENCE = [
    ("Jun 2023 – Present", "Data Analyst", "Fortuna Retail Private Limited",
     "Python automation · product data · Power BI & Tableau insights · Magento features"),
    ("6 months", "Computer Science Teacher", "A Tech Computer Institution",
     "Taught programming and CS concepts · built curriculum · mentored students"),
    ("2017 – 2020", "B.Voc. Software Development & E-Governance", "National Post Graduate College",
     "Programming · database management · web application development"),
    ("2015 – 2017", "Master's Diploma, Hardware & Networking", "Jawahar Computer Education",
     "IT infrastructure · network configuration · hardware troubleshooting"),
]
PROJECT = ("Property Database Management System", "ASP.NET MVC · SQL",
           ["Web app to manage real-estate property transactions online",
            "Database design, user interface and transaction management"])
CERTS = [("ADCA", "Advanced Diploma in Computer Applications"), ("CCC", "Course on Computer Concepts")]
HOBBIES = ["Gaming", "Arts", "Bike rides", "Travel", "Food"]

# ---------------- THEME ----------------
BG, PANEL, LINE = "#0d1117", "#161b22", "#30363d"
TEXT, MUTED = "#e6edf3", "#8b949e"
ACC, ACC2 = "#22d3ee", "#ff8a3d"
MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
SANS = "'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"

OUT = Path(__file__).parent / "profile" / "cards"

# Line icons, drawn on a 64x64 grid. Each path draws itself in, then the icon idles.
ICONS = {
    "Gaming": '<path d="M14 22q4-6 12-6h12q8 0 12 6l6 18q2 10-6 10q-5 0-9-7H23q-4 7-9 7q-8 0-6-10z"/>'
              '<path d="M20 28v10M15 33h10"/><circle cx="42" cy="30" r="2.5"/><circle cx="48" cy="36" r="2.5"/>',
    "Arts": '<path d="M32 10C17 10 8 20 8 32s10 22 22 22c4 0 6-3 4-7s0-8 5-8h7c7 0 10-4 10-10C56 18 46 10 32 10z"/>'
            '<circle cx="20" cy="28" r="3"/><circle cx="30" cy="20" r="3"/><circle cx="42" cy="22" r="3"/>',
    "Bike rides": '<circle cx="14" cy="42" r="9"/><circle cx="50" cy="42" r="9"/>'
                  '<path d="M14 42l10-14M50 42l-8-20h6M24 28q8-8 16-2l4 4"/><path d="M26 34h12v8H26zM14 42h12"/>',
    "Travel": '<circle cx="32" cy="32" r="22"/><path d="M32 6v6M32 52v6M6 32h6M52 32h6"/>'
              '<g class="needle"><path d="M32 18l6 14-6 14-6-14z"/></g>',
    "Food": '<path d="M8 32h48q0 18-24 18T8 32z"/><path d="M20 54h24M40 30l14-20M46 30l12-16"/>'
            '<g class="steam"><path d="M22 24q-4-5 0-10t0-10M32 24q-4-5 0-10t0-10"/></g>',
}
FACT_ICONS = {
    "pin": '<path d="M8 1a5 5 0 0 0-5 5c0 4 5 9 5 9s5-5 5-9a5 5 0 0 0-5-5z"/><circle cx="8" cy="6" r="1.8"/>',
    "bag": '<rect x="1.5" y="5" width="13" height="9" rx="1.5"/><path d="M5.5 5V3h5v2M1.5 9h13"/>',
    "cap": '<path d="M1 6l7-3 7 3-7 3zM4 7.5v3.5q4 3 8 0V7.5M15 6v4"/>',
}


def card(w, h, body, css=""):
    # GitHub serves README images through a proxy, so the SVG must be self-contained: no external fonts or files.
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
text{{font-family:{SANS};fill:{TEXT}}} .mono{{font-family:{MONO}}} .muted{{fill:{MUTED}}}
.acc{{fill:{ACC}}} .acc2{{fill:{ACC2}}}
.fade{{opacity:0;animation:fade .7s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes fade{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
.draw{{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.6s ease forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.sweep{{animation:sweep 7s ease-in-out infinite}}
@keyframes sweep{{0%,60%{{transform:translateX(-300px)}}100%{{transform:translateX({w+300}px)}}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.fade,.type,.pop{{opacity:1!important;transform:none!important;clip-path:none!important}}.draw{{stroke-dashoffset:0!important}}}}
</style>
<defs>
<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{ACC}"/><stop offset="1" stop-color="{ACC2}"/></linearGradient>
<clipPath id="frame"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14"/></clipPath>
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{BG}" stroke="{LINE}"/>
<g clip-path="url(#frame)">
{body}
<rect class="sweep" x="0" y="0" width="240" height="{h}" fill="url(#shine)" transform="skewX(-20)"/>
</g>
<rect x="1" y="1" width="{w-2}" height="3" rx="1.5" fill="url(#edge)" opacity=".9"/>
</svg>"""


def title(x, y, label):
    return (f'<text x="{x}" y="{y}" class="mono acc2 fade" font-size="13" letter-spacing="2">{escape(label.upper())}</text>'
            f'<line class="draw" pathLength="1" x1="{x}" y1="{y+10}" x2="{x+56}" y2="{y+10}" stroke="{ACC}" stroke-width="2"/>')


def header():
    photo = base64.b64encode((Path(__file__).parent / "photo_small.jpg").read_bytes()).decode()
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="300" />' for x in range(20, 1000, 40))
    grid += "".join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}" />' for y in range(20, 300, 40))
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" class="float" style="animation-delay:{d}s;animation-duration:{s}s"/>'
        for x, y, r, c, d, s in [(330, 40, 2, ACC, 0, 6), (560, 270, 2.5, ACC2, 1, 7), (960, 40, 2, ACC, 2, 5),
                                 (600, 30, 1.5, ACC2, .5, 8), (250, 280, 2, ACC, 1.5, 6), (900, 280, 1.5, ACC2, 3, 7)])
    heights = [40, 70, 55, 95, 80, 120, 105, 150]
    bars = "".join(
        f'<g class="grow" style="animation-delay:{.4+i*.1:.2f}s"><rect class="breathe" x="{640+i*38}" y="{250-bh}" '
        f'width="24" height="{bh}" rx="4" fill="url(#g)" style="animation-delay:{2+i*.25:.2f}s"/></g>'
        for i, bh in enumerate(heights))
    trend = "M" + " L".join(f"{652+i*38},{236-bh}" for i, bh in enumerate(heights))
    roles = "".join(f'<text x="290" y="152" class="mono acc2 role" font-size="18" style="animation-delay:{i*3}s">{escape(r)}</text>'
                    for i, r in enumerate(ROLES))
    facts = "".join(
        f'<g class="fade" style="animation-delay:{1.2+i*.2:.1f}s"><g transform="translate(290,{172+i*26})" fill="none" '
        f'stroke="{ACC}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{FACT_ICONS[k]}</g>'
        f'<text x="316" y="{185+i*26}" font-size="15" class="muted">{escape(t)}</text></g>' for i, (k, t) in enumerate(FACTS))
    css = f""".grid line{{stroke:{LINE};stroke-width:1;opacity:.35}}
.float{{opacity:.7;animation:float 6s ease-in-out infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-14px)}}}}
.grow{{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0);animation:grow 1s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes grow{{to{{transform:scaleY(1)}}}}
.breathe{{transform-box:fill-box;transform-origin:bottom;animation:breathe 2.6s ease-in-out infinite}}
@keyframes breathe{{0%,100%{{transform:scaleY(1)}}50%{{transform:scaleY(.82)}}}}
.ring{{transform-origin:150px 150px;animation:spin 16s linear infinite}}
.ring2{{transform-origin:150px 150px;animation:spin 24s linear infinite reverse}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.halo{{transform-origin:150px 150px;animation:halo 3s ease-out infinite}}
@keyframes halo{{from{{transform:scale(.9);opacity:.6}}to{{transform:scale(1.25);opacity:0}}}}
.cursor{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
.type{{clip-path:inset(0 100% 0 0);animation:type 1.4s .3s steps(24) forwards}}
@keyframes type{{to{{clip-path:inset(0 0 0 0)}}}}
.role{{opacity:0;animation:role 9s infinite}}
@keyframes role{{0%{{opacity:0;transform:translateY(10px)}}4%,30%{{opacity:1;transform:none}}34%,100%{{opacity:0;transform:translateY(-10px)}}}}
.scan{{animation:scan 5s linear infinite}} @keyframes scan{{from{{transform:translateX(0)}}to{{transform:translateX(320px)}}}}"""
    body = f"""<defs>
<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACC}"/><stop offset="1" stop-color="{ACC}" stop-opacity=".1"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{ACC}" stop-opacity=".25"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>
<clipPath id="c"><circle cx="150" cy="150" r="96"/></clipPath>
<clipPath id="chart"><rect x="630" y="60" width="330" height="192"/></clipPath>
</defs>
<g class="grid">{grid}</g>
<circle cx="150" cy="150" r="170" fill="url(#glow)"/>
{dots}
<circle class="halo" cx="150" cy="150" r="104" fill="none" stroke="{ACC}" stroke-width="2"/>
<circle class="ring" cx="150" cy="150" r="114" fill="none" stroke="{ACC}" stroke-width="3" stroke-dasharray="40 14 6 14"/>
<circle class="ring2" cx="150" cy="150" r="104" fill="none" stroke="{ACC2}" stroke-width="2" stroke-dasharray="2 8"/>
<image href="data:image/jpeg;base64,{photo}" x="54" y="54" width="192" height="192" clip-path="url(#c)"/>
<text x="290" y="70" class="mono muted" font-size="14">~/munna $ whoami<tspan class="cursor acc"> █</tspan></text>
<text x="290" y="118" font-size="40" font-weight="700" class="type">{escape(NAME)}</text>
{roles}
{facts}
<g clip-path="url(#chart)">{bars}
<rect class="scan" x="630" y="60" width="2" height="192" fill="{ACC}" opacity=".35"/></g>
<path class="draw" pathLength="1" d="{trend}" fill="none" stroke="{ACC2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="animation-delay:1.4s;animation-duration:1.8s"/>
<circle r="6" fill="{ACC2}" opacity="0"><set attributeName="opacity" to="1" begin="3.2s" fill="freeze"/>
<animateMotion dur="4s" begin="3.2s" repeatCount="indefinite" path="{trend}"/></circle>
<line x1="630" y1="252" x2="960" y2="252" stroke="{LINE}" stroke-width="2"/>
<text x="960" y="276" text-anchor="end" class="mono muted" font-size="12">insights ↗</text>
"""
    return card(1000, 300, body, css)


def numbers():
    """Odometer-style counters: each digit rolls up to its value."""
    cells, css = "", ""
    for d in range(10):
        css += f"@keyframes r{d}{{to{{transform:translateY({-d*40}px)}}}}\n"
    for i, (n, label) in enumerate(NUMBERS):
        x = 30 + i * 240
        width = 22 * len(n)
        cx = x + 110 - width / 2
        digits = ""
        for j, ch in enumerate(n):
            dx = cx + j * 22
            if ch.isdigit():
                col = "".join(f'<text x="{dx+11}" y="{68+k*40}" text-anchor="middle" font-size="34" font-weight="700" class="acc mono">{k}</text>' for k in range(10))
                digits += (f'<g clip-path="url(#win{i})"><g style="animation:r{ch} 1.6s {0.3+i*.2+j*.12:.2f}s cubic-bezier(.2,.9,.2,1) forwards">'
                           f'{col}</g></g>')
            else:
                digits += f'<text x="{dx+11}" y="68" text-anchor="middle" font-size="34" font-weight="700" class="acc2 mono">{escape(ch)}</text>'
        cells += (f'<clipPath id="win{i}"><rect x="{x}" y="36" width="220" height="42"/></clipPath>'
                  f'<g class="fade" style="animation-delay:{i*.12:.2f}s">'
                  f'<rect x="{x}" y="20" width="220" height="88" rx="10" fill="{PANEL}" stroke="{LINE}"/>{digits}'
                  f'<text x="{x+110}" y="96" text-anchor="middle" font-size="13" class="muted">{escape(label)}</text></g>')
    return card(1000, 128, cells, css)


def about():
    lines = [f'<tspan class="acc2">class</tspan> <tspan class="acc">Munna</tspan>:']
    lines += [f'    {k} = <tspan fill="#a5d6ff">{escape(v)}</tspan>' for k, v in ABOUT]
    lines += ['', '    <tspan class="acc2">def</tspan> <tspan class="acc">mission</tspan>(self):',
              '        <tspan class="acc2">return</tspan> <tspan fill="#a5d6ff">"find the story hidden in the numbers"</tspan>']
    rows = ""
    for i, ln in enumerate(lines):
        y = 92 + i * 24
        rows += (f'<text x="30" y="{y}" class="mono muted" font-size="14">{i+1:>2}</text>'
                 f'<text x="66" y="{y}" xml:space="preserve" class="mono type" font-size="15" '
                 f'style="animation-delay:{.3+i*.28:.2f}s">{ln}</text>')
    end_y = 92 + (len(lines) - 1) * 24
    css = """.type{clip-path:inset(0 100% 0 0);animation:type .45s steps(30) forwards}
@keyframes type{to{clip-path:inset(0 0 0 0)}}
.cursor{opacity:0;animation:show 0s forwards,blink 1s steps(1) infinite}
@keyframes show{to{opacity:1}} @keyframes blink{50%{opacity:0}}"""
    h = 120 + len(lines) * 24
    body = (f'<rect x="20" y="20" width="960" height="34" fill="{PANEL}"/>'
            f'<circle cx="40" cy="37" r="6" fill="#ff5f56"/><circle cx="60" cy="37" r="6" fill="#ffbd2e"/><circle cx="80" cy="37" r="6" fill="#27c93f"/>'
            f'<text x="500" y="42" text-anchor="middle" class="mono muted" font-size="13">about_me.py</text>'
            f'<line x1="56" y1="66" x2="56" y2="{h-24}" stroke="{LINE}"/>{rows}'
            f'<rect class="cursor" x="520" y="{end_y-15}" width="9" height="18" fill="{ACC}" style="animation-delay:{.3+len(lines)*.28:.2f}s,{.3+len(lines)*.28:.2f}s"/>')
    return card(1000, h, body, css)


def stack():
    body, y = title(30, 40, "tech stack"), 72
    n = 0
    for gi, (group, items) in enumerate(STACK):
        body += (f'<text x="30" y="{y+24}" class="mono muted fade" font-size="13" style="animation-delay:{gi*.2:.1f}s">{escape(group)}</text>')
        x = 210
        for name, color in items:
            w = 36 + len(name) * 8.4
            body += (f'<g class="pop" style="animation-delay:{.2+n*.09:.2f}s">'
                     f'<rect x="{x}" y="{y}" width="{w:.0f}" height="38" rx="19" fill="{PANEL}" stroke="{color}" stroke-opacity=".7"/>'
                     f'<circle cx="{x+19}" cy="{y+19}" r="5" fill="{color}" class="pulse" style="animation-delay:{n*.4:.1f}s"/>'
                     f'<text x="{x+32}" y="{y+24}" font-size="14">{escape(name)}</text></g>')
            x += w + 12
            n += 1
        y += 54
    css = """.pop{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop .5s cubic-bezier(.3,1.6,.5,1) forwards}
@keyframes pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-in-out infinite}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.5)}}"""
    return card(1000, y + 10, body, css)


def experience():
    step = 86
    last = 90 + (len(EXPERIENCE) - 1) * step
    body = title(30, 40, "experience & education")
    body += (f'<line x1="46" y1="90" x2="46" y2="{last}" stroke="{LINE}" stroke-width="2"/>'
             f'<line class="draw" pathLength="1" x1="46" y1="90" x2="46" y2="{last}" stroke="url(#edge)" stroke-width="2" style="animation-duration:2.4s"/>')
    for i, (when, role, org, what) in enumerate(EXPERIENCE):
        y = 90 + i * step
        dot = ACC if i < 2 else ACC2
        live = ""
        if i == 0:
            live = (f'<circle cx="46" cy="{y}" r="8" fill="none" stroke="{ACC}" class="ping"/>'
                    f'<rect x="{80 + len(role)*9.6:.0f}" y="{y-11}" width="44" height="18" rx="9" fill="{ACC}" fill-opacity=".15" stroke="{ACC}"/>'
                    f'<text x="{102 + len(role)*9.6:.0f}" y="{y+2}" text-anchor="middle" class="mono acc" font-size="10">NOW</text>')
        body += (f'<g class="fade" style="animation-delay:{.3+i*.5:.1f}s">{live}'
                 f'<circle cx="46" cy="{y}" r="8" fill="{BG}" stroke="{dot}" stroke-width="3"/>'
                 f'<text x="74" y="{y+5}" font-size="17" font-weight="700">{escape(role)}</text>'
                 f'<text x="970" y="{y+5}" text-anchor="end" class="mono muted" font-size="13">{escape(when)}</text>'
                 f'<text x="74" y="{y+28}" font-size="14" class="acc">{escape(org)}</text>'
                 f'<text x="74" y="{y+50}" font-size="13" class="muted">{escape(what)}</text></g>')
    css = """.ping{transform-box:fill-box;transform-origin:center;animation:ping 2s ease-out infinite}
@keyframes ping{from{transform:scale(1);opacity:.9}to{transform:scale(2.6);opacity:0}}"""
    return card(1000, 90 + len(EXPERIENCE) * step, body, css)


def project():
    name, tech, points = PROJECT
    body = title(30, 40, "key project")
    body += (f'<text x="30" y="92" font-size="20" font-weight="700" class="fade">{escape(name)}</text>'
             f'<text x="30" y="118" class="mono acc2 fade" font-size="14" style="animation-delay:.2s">{escape(tech)}</text>')
    body += "".join(f'<text x="30" y="{150+i*24}" font-size="14" class="muted fade" style="animation-delay:{.4+i*.2:.1f}s">'
                    f'<tspan class="acc">▸</tspan> {escape(p)}</text>' for i, p in enumerate(points))
    # Schema sketch of the project's database: tables pop in, relations draw, a record travels between them.
    tables = [(560, 70, "properties", ["id", "address", "price"]), (790, 70, "owners", ["id", "name", "phone"]),
              (675, 200, "transactions", ["id", "property_id", "owner_id"])]
    for i, (x, y, t, cols) in enumerate(tables):
        rows = "".join(f'<text x="{x+12}" y="{y+44+k*18}" class="mono muted" font-size="11">{c}</text>' for k, c in enumerate(cols))
        body += (f'<g class="fade" style="animation-delay:{.5+i*.3:.1f}s">'
                 f'<rect x="{x}" y="{y}" width="150" height="{30+len(cols)*18}" rx="8" fill="{PANEL}" stroke="{LINE}"/>'
                 f'<rect x="{x}" y="{y}" width="150" height="24" rx="8" fill="{ACC}" fill-opacity=".14"/>'
                 f'<text x="{x+12}" y="{y+17}" class="mono acc" font-size="12" font-weight="700">{t}</text>{rows}</g>')
    rel1 = "M635 154 V180 H700 V200"
    rel2 = "M865 154 V180 H800 V200"
    for d in (rel1, rel2):
        body += (f'<path class="draw" pathLength="1" d="{d}" fill="none" stroke="{ACC2}" stroke-width="2" '
                 f'stroke-dasharray="1" style="animation-delay:1.4s"/>')
    for d, delay in ((rel1, 2.4), (rel2, 3.4)):
        body += (f'<circle r="4" fill="{ACC2}" opacity="0"><set attributeName="opacity" to="1" begin="{delay}s" fill="freeze"/>'
                 f'<animateMotion dur="2s" begin="{delay}s" repeatCount="indefinite" path="{d}"/></circle>')
    body += title(30, 236, "certifications")
    for i, (short, long) in enumerate(CERTS):
        x = 30 + i * 250
        body += (f'<g class="fade" style="animation-delay:{.8+i*.2:.1f}s">'
                 f'<rect x="{x}" y="262" width="236" height="48" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
                 f'<text x="{x+14}" y="284" class="mono acc2" font-size="14" font-weight="700">{short}</text>'
                 f'<text x="{x+14}" y="301" class="muted" font-size="11">{escape(long)}</text></g>')
    return card(1000, 330, body)


def hobbies():
    body = title(30, 40, "when the laptop closes")
    for i, label in enumerate(HOBBIES):
        x = 30 + i * 190
        body += (f'<g class="fade" style="animation-delay:{i*.15:.2f}s">'
                 f'<rect x="{x}" y="66" width="174" height="130" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
                 f'<g class="idle" style="animation-delay:{i*.5:.1f}s"><g transform="translate({x+55},78)" fill="none" '
                 f'stroke="{ACC if i % 2 == 0 else ACC2}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
                 + ICONS[label].replace("<path", f'<path pathLength="1" class="draw" style="animation-delay:{.3+i*.2:.1f}s"')
                 .replace("<circle", f'<circle pathLength="1" class="draw" style="animation-delay:{.3+i*.2:.1f}s"')
                 + f'</g></g><text x="{x+87}" y="178" text-anchor="middle" font-size="15">{escape(label)}</text></g>')
    css = """.idle{animation:idle 3.2s ease-in-out infinite}
@keyframes idle{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
.needle{transform-origin:32px 32px;animation:needle 4s ease-in-out infinite}
@keyframes needle{0%,100%{transform:rotate(-25deg)}50%{transform:rotate(35deg)}}
.steam{animation:steam 2.4s 2s ease-in-out infinite}
@keyframes steam{0%,100%{opacity:.3;transform:translateY(0)}50%{opacity:1;transform:translateY(-3px)}}"""
    return card(1000, 216, body, css)


def footer():
    wave = "M0 60 " + " ".join(f"Q{x+25} {30 if (x//50)%2==0 else 90} {x+50} 60" for x in range(0, 2100, 50))
    body = (f'<path class="wave" d="{wave}" fill="none" stroke="{ACC}" stroke-width="2" opacity=".35"/>'
            f'<path class="wave2" d="{wave}" fill="none" stroke="{ACC2}" stroke-width="2" opacity=".25"/>'
            f'<rect x="300" y="38" width="400" height="44" rx="22" fill="{BG}" stroke="{LINE}"/>'
            f'<text x="500" y="66" text-anchor="middle" font-size="15">Thanks for visiting · <tspan class="acc">let\'s talk data</tspan></text>')
    css = """.wave{animation:wave 6s linear infinite}.wave2{animation:wave 9s linear infinite reverse}
@keyframes wave{from{transform:translateX(0)}to{transform:translateX(-100px)}}"""
    return card(1000, 120, body, css)


CARDS = {"01-header": header, "02-numbers": numbers, "03-about": about, "04-stack": stack,
         "05-experience": experience, "06-project": project, "07-hobbies": hobbies, "08-footer": footer}

if __name__ == "__main__":
    import xml.dom.minidom
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in CARDS.items():
        svg = fn()
        xml.dom.minidom.parseString(svg)  # fail fast on broken markup
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        print("wrote", name, len(svg), "bytes")
