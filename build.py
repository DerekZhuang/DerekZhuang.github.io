#!/usr/bin/env python3
"""Build the portfolio website into docs/ (the folder GitHub Pages serves).

Edit project text in src/projects/<slug>.html, edit the list below to
change titles, summaries or order, then run:  python3 build.py

The order of PROJECTS is the order of the site. The first project is the
one featured at the top of the home page, so moving a project to the top
of the list makes it the lead.

Figures: originals live in src/img/. After adding or replacing one, run
make_images.py (needs Pillow) before build.py. Pages keep naming the
original file (p1_wiring.jpg); the build points them at the WebP versions.
"""
import json
import re
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
SRC = ROOT / "src" / "projects"
OUT = ROOT / "docs"
IMAGES = json.loads((ROOT / "src" / "img" / "manifest.json").read_text(encoding="utf-8"))
# How wide a figure is on screen, for choosing between the image sizes. A figure
# that is shown wider than half the window carries its own sizes="..." in the page.
DEFAULT_SIZES = "(max-width: 600px) 100vw, (max-width: 1100px) 50vw, 640px"
STANDING = "Electrical Engineering sophomore at Virginia Tech"
# Home page sections, in order. Each project names its group in PROJECTS.
GROUPS = [("boards", "Boards"), ("robotics", "Robotics"), ("other", "Other")]

NAME = "Derek (Ziheng) Zhuang"
SHORT_NAME = "Derek Zhuang"
EMAIL = "derekzhuang12345@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/derek-zhuang-6246352b1"
PDF = "https://drive.google.com/file/d/1knBHxL6q7wfWigkeNkA8Oi-ZfvWAPpQj/view"
UPDATED = "Dec 2026"
# Set this once the site is live (for example "https://username.github.io/portfolio")
# so shared links show a preview image. Leave empty until then.
SITE_URL = "https://derekzhuang.github.io"

PROJECTS = [
    {
        "group": "Boards",
        "slug": "bolt-underglow",
        "title": "BOLT under-glow controller board",
        "where": "BOLT at Virginia Tech, started October 2026",
        "byline": "BOLT Controls, Virginia Tech's electric motorcycle team. Project started in October 2026, with the schematic and PCB layout done in Altium Designer.",
        "summary": "An LED controller board on the bike's CAN bus: two schematic revisions, a design review that found three problems, and a four-layer layout routed to zero design rule violations. Fabrication is planned for the start of spring 2027.",
        "thumb": "b_layout.jpg", "thumb_size": (1390, 1389), "thumb_pos": "50% 50%",
        "thumb_alt": "Routed four-layer PCB layout of the under-glow board",
        "sections": [("schematic", "Schematic"), ("review", "Design review"), ("layout", "PCB layout"), ("strips", "LED strips")],
    },
    {
        "group": "Boards",
        "slug": "bolt-wheel-speed",
        "title": "BOLT wheel speed sensor board",
        "where": "BOLT at Virginia Tech, started October 2026",
        "byline": "BOLT Controls, Virginia Tech's electric motorcycle team. Project started in October 2026, with the schematic and PCB layout done in Altium Designer.",
        "summary": "A second CAN board for the bike, built on the under-glow board's base: it reads Hall effect wheel speed sensors on both wheels and reports over CAN. Rev 2 shrank the two-layer board from 1.9 to 1.6 in square and moved to the Infineon TLE4922 sensor. Rev 3 adds the second sensor input and a 20-pin microcontroller by putting parts on both sides, and passes design rule check.",
        "thumb": "w_board3.jpg", "thumb_size": (1042, 1030), "thumb_pos": "50% 50%", "thumb_line": True,
        "thumb_alt": "3D view of the Rev 3 wheel speed board",
        "sections": [("connectors", "Connectors"), ("layout", "PCB layout"), ("mcu", "Microcontroller"), ("sensor", "Sensor"), ("target", "Target ring"), ("rationale", "Design rationale")],
    },
    {
        "group": "Boards",
        "slug": "bolt-a2c",
        "title": "BOLT A2C: anything-to-CAN test board",
        "where": "BOLT at Virginia Tech, taken over December 2026",
        "byline": "BOLT Controls, Virginia Tech's electric motorcycle team. An existing project I took over in December 2026 and am rebuilding in Altium Designer.",
        "summary": "Plug a sensor in and A2C puts whatever it outputs (UART, SPI, I2C or analog) on the CAN bus, which makes it a test tool for trying sensors. I inherited the design, reviewed it, and am rebuilding it around one sensor port, 3.3 V or 5 V sensor power, 12 V input and a new microcontroller.",
        "thumb": "a_plan.png", "thumb_size": (1530, 700), "thumb_pos": "50% 50%", "thumb_line": True,
        "thumb_alt": "Block diagram of the planned A2C rebuild",
        "sections": [("inherited", "What I inherited"), ("review", "Review"), ("firstpass", "First pass"), ("rebuild", "Rebuild"), ("mcu", "Microcontroller"), ("status", "Status")],
    },
    {
        "group": "Robotics",
        "slug": "robot-electrical",
        "title": "2026 robot electrical system",
        "where": "FRC Team 6560, 2026 season",
        "byline": "FRC Team 6560, 2026 season. I designed the lattice belly pan and wired the entire robot.",
        "summary": "I wired the whole robot on 12 AWG copper-clad aluminum after checking the rules, and split CAN into two buses so a mechanism fault cannot take down the drivetrain. That split kept us playing defense when a crushed wire took out the mechanism bus.",
        "thumb": "p1_wiring.jpg", "thumb_size": (1520, 1430), "thumb_pos": "58% 50%",
        "thumb_alt": "Underside of the 2026 robot with its wiring, power distribution hub and fuse panels",
    },
    {
        "group": "Robotics",
        "slug": "turret",
        "title": "Turret wire management",
        "where": "FRC Team 6560, fall 2025 through the 2026 season",
        "byline": "FRC Team 6560, fall 2025 research through the 2026 competition robot. I designed and built the wire routing. The turret structure and shooter belong to the team.",
        "summary": "Every power and CAN wire has to follow a turret that turns about 400°. The printed V1 cracked in collision practice, so V2 went the opposite way and ran all 28 official 2026 matches without a repair.",
        "thumb": "p2_v2.jpg", "thumb_size": (1500, 1141), "thumb_pos": "38% 50%",
        "thumb_alt": "Turret on the 2026 robot with the V2 wire routing channel and cable sleeve",
        "sections": [("concept", "Concept"), ("v1", "V1"), ("v2", "Why V2 replaced V1")],
    },
    {
        "group": "Robotics",
        "slug": "belly-pans",
        "title": "Belly pans: where the electronics live",
        "where": "FRC Team 6560, 2025 offseason",
        "byline": "FRC Team 6560, 2025 offseason robot, July to August 2025. My first belly pan, designed in SolidWorks, with the electronics layout planned around the wiring.",
        "summary": "My first belly pan: a half-width lattice pan laid out around the wiring, cut on the team CNC the same night I finished the design.",
        "thumb": "p3_robot.jpg", "thumb_size": (1000, 910), "thumb_pos": "50% 50%",
        "thumb_alt": "Belly pan with electronics in the full robot CAD model",
    },
    {
        "group": "Other",
        "slug": "h2gp",
        "title": "H2GP fuel cell race car electronics",
        "where": "H2GP hydrogen fuel cell racing, January 2025 to June 2026",
        "byline": "H2GP hydrogen fuel cell racing, January 2025 to June 2026. Crew member, then Driver and Electrical/Battery Systems Lead from August 2025.",
        "summary": "I proposed, built, and bench-tested the buck stage that steps a split hydrogen fuel cell down to the car's 1S LiPo, which ran the full season without a failure. I also built the telemetry and controller hardware from a teammate's design and drove at the California regional.",
        "thumb": "g_buck.jpg", "thumb_size": (1500, 1490), "thumb_pos": "50% 70%",
        "thumb_alt": "Four stacked buck converter modules on the bench",
        "sections": [("power", "Power stage"), ("controller", "Replacing the stock PCB"), ("battery", "Battery circuit"), ("telemetry", "Telemetry"), ("race", "Race day")],
    },
    {
        "group": "Other",
        "slug": "hatch",
        "title": "Hatch, a full-stack marketplace",
        "where": "A friend's startup, July to August 2026",
        "byline": "A friend's startup MVP, July to August 2026. I took over development and wrote 91 of the 93 commits on main. "
                  '<a href="https://github.com/tobyzijin925-web/projectHatch">github.com/tobyzijin925-web/projectHatch</a>',
        "summary": "A Node.js and SQLite backend with no npm dependencies, a 14-table schema with the task lifecycle enforced in the database, and a server-side AI intake assistant.",
        "thumb": "h_intake.jpg", "thumb_size": (1600, 887), "thumb_pos": "50% 0%", "thumb_line": True,
        "thumb_alt": "Hatch intake page",
    },
]

INTRO = (
    "I work on the electrical side of competition machines: power distribution, wiring, and deciding where the "
    "electronics go. I was Electrical Lead on FRC Team 6560 for 2025-26 and now mentor the team. I also drove and "
    "ran the electrical and battery systems for an "
    '<a href="projects/h2gp.html">H2GP hydrogen fuel-cell race car</a>. On the Controls subteam at BOLT, '
    "Virginia Tech's electric motorcycle team, I am designing an "
    '<a href="projects/bolt-underglow.html">LED controller board</a> and a <a href="projects/bolt-wheel-speed.html">wheel speed sensor board</a>, and rebuilding <a href="projects/bolt-a2c.html">A2C</a>, a test board that puts any sensor on CAN. I am working toward PCB and chip design.'
)


def page(title, body, depth, description, block_label, image=None, home=False):
    up = "../" * depth
    full_title = NAME if home else f"{escape(title)} | {NAME}"
    og = ""
    if SITE_URL and image:
        og = f'\n<meta property="og:image" content="{SITE_URL.rstrip("/")}/assets/img/{image}">'
    brand = "" if home else f'\n  <a class="brand" href="{up}index.html">{NAME}</a>'
    all_projects = "" if home else f'\n    <a href="{up}index.html">All projects</a>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{escape(description)}">{og}
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head{' home' if home else ''}"><div class="in">{brand}
  <nav aria-label="Site">{all_projects}
    <a href="{PDF}">Portfolio PDF</a>
    <a href="{LINKEDIN}">LinkedIn</a>
    <a href="mailto:{EMAIL}">Email</a>
  </nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="tb{' home-tb' if home else ''}"><div class="cells">
  <span><b>{SHORT_NAME}</b>Engineering portfolio</span>
  <span>{escape(block_label)}</span>
  <span>Updated {UPDATED}. <a href="{PDF}">PDF version</a></span>
</div></footer>
<script src="{up}assets/js/site.js" defer></script>
</body>
</html>
"""


def card(p, feature=False):
    w, h = p["thumb_size"]
    cls = "thumb line" if p.get("thumb_line") else "thumb"
    pos = f' style="object-position:{p["thumb_pos"]};"' if feature else ""
    # The lead photo is the first thing on the home page, so it loads first and at full priority.
    load = ' sizes="(max-width: 820px) 100vw, 58vw" fetchpriority="high"' if feature else ' loading="lazy"'
    extra = " feature" if feature else ""
    # The lead project is a section of its own (h2); the rest sit under their group's h2.
    tag = "h2" if feature else "h3"
    return f"""<a class="project{extra}" href="projects/{p['slug']}.html">
    <div class="{cls}"><img src="assets/img/{p['thumb']}" width="{w}" height="{h}" alt="{escape(p['thumb_alt'])}"{pos}{load}></div>
    <div class="words">
      <{tag}>{escape(p['title'])}</{tag}>
      <div class="where">{escape(p['where'])}</div>
      <p class="sum">{escape(p['summary'])}</p>
    </div>
  </a>"""


def build_home():
    lead, rest = PROJECTS[0], PROJECTS[1:]
    sections = []
    for gid, label in GROUPS:
        members = [p for p in rest if p["group"] == label]
        if not members:
            continue
        items = "\n".join(f"  <li>{card(p)}</li>" for p in members)
        sections.append(f"""<section class="more" id="{gid}">
  <h2>{escape(label)}</h2>
  <ul class="work">
{items}
  </ul>
</section>""")
    groups_html = "\n".join(sections)
    body = f"""<div class="wrap">
<section class="hero">
  <div class="who">
    <h1 class="display">{NAME}</h1>
    <p class="byline">{STANDING}</p>
    <div class="prose"><p class="lead">{INTRO}</p></div>
    <div class="contact">
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="{LINKEDIN}">linkedin.com/in/derek-zhuang-6246352b1</a>
    </div>
  </div>
  {card(lead, feature=True)}
</section>
{groups_html}
</div>"""
    desc = ("Engineering portfolio of Derek Zhuang, electrical engineering student at Virginia Tech: "
            "robot electrical systems, PCB design, and wire management.")
    html = page(NAME, body, 0, desc, "Index of projects", image=lead["thumb"], home=True)
    (OUT / "index.html").write_text(web_images(html), encoding="utf-8")


def link_figures(content):
    """Give each figure an id (fig-N) and turn 'Fig. N' references into links to it."""
    parts = content.split("<figure")
    out = [parts[0]]
    for part in parts[1:]:
        m = re.search(r"<b>Fig\. (\d+)</b>", part)
        out.append(f'<figure id="fig-{m.group(1)}"' + part if m else "<figure" + part)
    content = "".join(out)
    return re.sub(r'<span class="ref">Fig\. (\d+)([^<]*)</span>',
                  r'<a class="ref" href="#fig-\1">Fig. \1\2</a>', content)


def web_images(html):
    """Point every figure at its WebP files and let the browser pick a size.

    Pages name the original (assets/img/p1_wiring.jpg). This swaps in
    p1_wiring.webp, adds the smaller versions listed in the manifest as a
    srcset, and sends the viewer link to the full-size WebP.
    """
    def img(m):
        before, path, stem, after = m.group(1), m.group(2), m.group(3), m.group(4)
        info = IMAGES[stem]
        attrs = before + after
        out = f'<img{before}src="{path}{stem}.webp"'
        if info["widths"]:
            steps = [f'{path}{stem}-{w}.webp {w}w' for w in info["widths"]] + [f'{path}{stem}.webp {info["w"]}w']
            out += f' srcset="{", ".join(steps)}"'
            if "sizes=" not in attrs:
                out += f' sizes="{DEFAULT_SIZES}"'
        return out + after + ">"
    html = re.sub(r'<img([^>]*?)src="((?:\.\./)?assets/img/)([\w-]+)\.(?:jpe?g|png)"([^>]*)>', img, html)
    return re.sub(r'(<a class="zoom" href="(?:\.\./)?assets/img/[\w-]+)\.(?:jpe?g|png)"', r'\1.webp"', html)


def build_projects():
    (OUT / "projects").mkdir(parents=True, exist_ok=True)
    n = len(PROJECTS)
    for i, p in enumerate(PROJECTS):
        content = link_figures((SRC / f"{p['slug']}.html").read_text(encoding="utf-8"))
        onpage = ""
        if p.get("sections"):
            links = "".join(f'<a href="#{sid}">{escape(label)}</a>' for sid, label in p["sections"])
            onpage = f'\n  <nav class="onpage" aria-label="On this page"><span>On this page</span>{links}</nav>'
        head = f"""<header class="page-head">
  <h1 class="display">{escape(p['title'])}</h1>
  <p class="byline">{p['byline']}</p>{onpage}
</header>"""
        # A page can place its own title with <!--head--> (beside its lead figure).
        if "<!--head-->" in content:
            content = content.replace("<!--head-->", head)
        else:
            content = head + "\n" + content
        prev_p = PROJECTS[i - 1] if i > 0 else None
        next_p = PROJECTS[i + 1] if i < n - 1 else None
        nav = '<nav class="next" aria-label="More projects">'
        if prev_p:
            nav += f'<div><span>Previous</span><a href="{prev_p["slug"]}.html">{escape(prev_p["title"])}</a></div>'
        if next_p:
            nav += f'<div class="fwd"><span>Next</span><a href="{next_p["slug"]}.html">{escape(next_p["title"])}</a></div>'
        nav += "</nav>"
        body = f"""<article class="wrap">
{content}
{nav}
</article>"""
        html = page(p["title"], body, 1, p["summary"], p["title"], image=p["thumb"])
        (OUT / "projects" / f"{p['slug']}.html").write_text(web_images(html), encoding="utf-8")


if __name__ == "__main__":
    build_home()
    build_projects()
    (OUT / ".nojekyll").write_text("")
    print(f"Built {len(PROJECTS) + 1} pages into {OUT}")
