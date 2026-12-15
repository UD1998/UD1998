"""Builds the animated SVG cards for the GitHub profile README.

Run: python render.py  ->  writes profile/cards/*.svg
Edit the DATA section below and run again to change the profile.
"""
import base64
from html import escape
from pathlib import Path

# ---------------- DATA (from CV) ----------------
NAME = "Munna Singh Rawat"
HANDLE = "UD1998"
ROLE = "Data Analyst"
TAGLINE = "Turning raw data into decisions"
FACTS = [
    ("📍", "Lucknow, India"),
    ("💼", "Data Analyst @ Fortuna Retail Pvt. Ltd."),
    ("🎓", "B.Voc. Software Development & E-Governance"),
]
NUMBERS = [("2023", "analyst since"), ("4+", "BI tools"), ("1", "web app shipped"), ("2", "languages")]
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
    ("Python", "#3776AB"), ("SQL", "#4479A1"), ("Advanced Excel", "#217346"),
    ("Power BI", "#F2C811"), ("Tableau", "#E97627"), ("Matplotlib", "#11557C"),
    ("Seaborn", "#4C72B0"), ("Magento", "#EE672F"), ("ASP.NET MVC", "#512BD4"),
    ("Photoshop", "#31A8FF"), ("MS Office", "#D83B01"), ("Data Visualization", "#22D3EE"),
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
HOBBIES = [("🎮", "Gaming"), ("🎨", "Arts"), ("🏍️", "Bike rides"), ("🧭", "Travel"), ("🍜", "Food")]
CERTS = ["ADCA — Advanced Diploma in Computer Applications", "CCC — Course on Computer Concepts"]

# ---------------- THEME ----------------
BG, PANEL, LINE = "#0d1117", "#161b22", "#30363d"
TEXT, MUTED = "#e6edf3", "#8b949e"
ACC, ACC2 = "#22d3ee", "#ff8a3d"
MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
SANS = "'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"

OUT = Path(__file__).parent / "profile" / "cards"


def card(w, h, body, css=""):
    # GitHub serves README images through a proxy, so the SVG must be self-contained: no external fonts or files.
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
text{{font-family:{SANS};fill:{TEXT}}} .mono{{font-family:{MONO}}} .muted{{fill:{MUTED}}}
.acc{{fill:{ACC}}} .acc2{{fill:{ACC2}}}
.fade{{opacity:0;animation:fade .6s ease forwards}}
@keyframes fade{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
{css}
</style>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{BG}" stroke="{LINE}"/>
{body}
</svg>"""


def title(x, y, label):
    return (f'<text x="{x}" y="{y}" class="mono acc2" font-size="13" letter-spacing="2">// {escape(label.upper())}</text>'
            f'<line x1="{x}" y1="{y+10}" x2="{x+60}" y2="{y+10}" stroke="{ACC}" stroke-width="2"/>')


def header():
    photo = base64.b64encode((Path(__file__).parent / "photo_small.jpg").read_bytes()).decode()
    bars = ""
    heights = [40, 70, 55, 95, 80, 120, 105, 150]
    for i, bh in enumerate(heights):
        x = 640 + i * 38
        bars += (f'<rect x="{x}" y="{250-bh}" width="24" height="{bh}" rx="4" fill="url(#g)" '
                 f'class="bar" style="animation-delay:{i*0.12:.2f}s"/>')
    pts = " ".join(f"{652 + i*38},{250-bh-14}" for i, bh in enumerate(heights))
    facts = "".join(
        f'<text x="290" y="{186 + i*24}" font-size="15" class="fade" style="animation-delay:{0.9+i*0.2:.1f}s">'
        f'{e}  <tspan class="muted">{escape(t)}</tspan></text>' for i, (e, t) in enumerate(FACTS))
    css = f""".bar{{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0);animation:grow 1s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes grow{{to{{transform:scaleY(1)}}}}
.trend{{stroke-dasharray:420;stroke-dashoffset:420;animation:draw 2s 1.2s ease forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.ring{{transform-origin:150px 150px;animation:spin 14s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.cursor{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
.type{{clip-path:inset(0 100% 0 0);animation:type 1.4s .3s steps(28) forwards}}
@keyframes type{{to{{clip-path:inset(0 0 0 0)}}}}"""
    body = f"""<defs>
<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACC}"/><stop offset="1" stop-color="{ACC}" stop-opacity=".15"/></linearGradient>
<clipPath id="c"><circle cx="150" cy="150" r="96"/></clipPath>
</defs>
<circle class="ring" cx="150" cy="150" r="112" fill="none" stroke="{ACC}" stroke-width="3" stroke-dasharray="18 10 4 10"/>
<circle cx="150" cy="150" r="100" fill="none" stroke="{ACC2}" stroke-width="2" opacity=".6"/>
<image href="data:image/jpeg;base64,{photo}" x="54" y="54" width="192" height="192" clip-path="url(#c)"/>
<text x="290" y="70" class="mono muted" font-size="14">&gt; whoami<tspan class="cursor acc">_</tspan></text>
<text x="290" y="118" font-size="40" font-weight="700" class="type">{escape(NAME)}</text>
<text x="290" y="150" class="mono acc2 fade" font-size="17" style="animation-delay:.7s">{escape(ROLE)} · {escape(TAGLINE)}</text>
{facts}
{bars}
<polyline class="trend" points="{pts}" fill="none" stroke="{ACC2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<line x1="630" y1="250" x2="950" y2="250" stroke="{LINE}" stroke-width="2"/>
"""
    return card(1000, 300, body, css)


def numbers():
    w = 1000
    cells = ""
    for i, (n, label) in enumerate(NUMBERS):
        x = 30 + i * 240
        cells += (f'<g class="fade" style="animation-delay:{i*0.15:.2f}s">'
                  f'<rect x="{x}" y="20" width="220" height="80" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
                  f'<text x="{x+110}" y="62" text-anchor="middle" font-size="30" font-weight="700" class="acc">{escape(n)}</text>'
                  f'<text x="{x+110}" y="86" text-anchor="middle" font-size="13" class="muted">{escape(label)}</text></g>')
    return card(w, 120, cells)


def about():
    lines = [f'<tspan class="acc2">class</tspan> <tspan class="acc">Munna</tspan>:']
    lines += [f'    {k} = <tspan fill="#a5d6ff">{escape(v)}</tspan>' for k, v in ABOUT]
    lines += ['', '    <tspan class="acc2">def</tspan> <tspan class="acc">mission</tspan>(self):',
              '        <tspan class="acc2">return</tspan> <tspan fill="#a5d6ff">"find the story hidden in the numbers"</tspan>']
    body = title(30, 40, "about me") + "".join(
        f'<text x="30" y="{90 + i*24}" xml:space="preserve" class="mono fade" font-size="15" style="animation-delay:{i*0.12:.2f}s">'
        f'<tspan class="muted">{i+1:>2}  </tspan>{ln}</text>' for i, ln in enumerate(lines))
    return card(1000, 110 + len(lines) * 24, body)


def stack():
    chips, x, y = "", 30, 80
    for i, (name, color) in enumerate(STACK):
        w = 30 + len(name) * 9
        if x + w > 970:
            x, y = 30, y + 52
        chips += (f'<g class="fade" style="animation-delay:{i*0.08:.2f}s">'
                  f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="19" fill="{PANEL}" stroke="{color}"/>'
                  f'<circle cx="{x+18}" cy="{y+19}" r="5" fill="{color}"/>'
                  f'<text x="{x+30}" y="{y+24}" font-size="14">{escape(name)}</text></g>')
        x += w + 12
    return card(1000, y + 70, title(30, 40, "tech stack") + chips)


def experience():
    body = title(30, 40, "experience & education")
    for i, (when, role, org, what) in enumerate(EXPERIENCE):
        y = 90 + i * 86
        dot = ACC if i < 2 else ACC2
        body += (f'<g class="fade" style="animation-delay:{i*0.25:.2f}s">'
                 f'<circle cx="46" cy="{y}" r="8" fill="{BG}" stroke="{dot}" stroke-width="3"/>'
                 f'<text x="74" y="{y+5}" font-size="17" font-weight="700">{escape(role)}</text>'
                 f'<text x="970" y="{y+5}" text-anchor="end" class="mono muted" font-size="13">{escape(when)}</text>'
                 f'<text x="74" y="{y+28}" font-size="14" class="acc">{escape(org)}</text>'
                 f'<text x="74" y="{y+50}" font-size="13" class="muted">{escape(what)}</text></g>')
    body = f'<line x1="46" y1="90" x2="46" y2="{90 + (len(EXPERIENCE)-1)*86}" stroke="{LINE}" stroke-width="2"/>' + body
    return card(1000, 90 + len(EXPERIENCE) * 86, body)


def project():
    name, tech, points = PROJECT
    body = title(30, 40, "key project") + (
        f'<text x="30" y="92" font-size="20" font-weight="700" class="fade">🏠 {escape(name)}</text>'
        f'<text x="30" y="118" class="mono acc2 fade" font-size="14" style="animation-delay:.2s">{escape(tech)}</text>')
    body += "".join(f'<text x="30" y="{150 + i*24}" font-size="14" class="muted fade" style="animation-delay:{.4+i*.2:.1f}s">▹ {escape(p)}</text>'
                    for i, p in enumerate(points))
    body += title(560, 40, "certifications") + "".join(
        f'<text x="560" y="{92 + i*30}" font-size="14" class="fade" style="animation-delay:{.3+i*.2:.1f}s">🏅 {escape(c)}</text>'
        for i, c in enumerate(CERTS))
    return card(1000, 200, body)


def hobbies():
    body = title(30, 40, "when the laptop closes")
    for i, (emo, label) in enumerate(HOBBIES):
        x = 30 + i * 190
        body += (f'<g class="hob" style="animation-delay:{i*0.3:.1f}s">'
                 f'<rect x="{x}" y="70" width="170" height="110" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
                 f'<text x="{x+85}" y="128" text-anchor="middle" font-size="40">{emo}</text>'
                 f'<text x="{x+85}" y="162" text-anchor="middle" font-size="15">{escape(label)}</text></g>')
    css = (".hob{transform-box:fill-box;transform-origin:center;animation:bob 3s ease-in-out infinite}"
           "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}")
    return card(1000, 200, body, css)


def footer():
    body = (f'<text x="500" y="52" text-anchor="middle" class="mono" font-size="16">'
            f'<tspan class="acc">SELECT</tspan> thanks <tspan class="acc">FROM</tspan> visitors '
            f'<tspan class="acc">WHERE</tspan> you = <tspan class="acc2">\'awesome\'</tspan>;</text>')
    return card(1000, 90, body)


CARDS = {"01-header": header, "02-numbers": numbers, "03-about": about, "04-stack": stack,
         "05-experience": experience, "06-project": project, "07-hobbies": hobbies, "08-footer": footer}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in CARDS.items():
        svg = fn()
        assert svg.startswith("<svg") and svg.rstrip().endswith("</svg>"), name
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        print("wrote", name, len(svg), "bytes")
