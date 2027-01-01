"""Edit the data below, then run:  python build.py   (regenerates index.html and work/*.html)

Contacts, CV and portrait live in assets/config.js and need no rebuild.
"""
import html
import os
import re

e = html.escape
IMG = "assets/img/"

# ---------------------------------------------------------------- projects
# Optional keys: role, period, results, background, overview, execution, sheets, small (low-res cover)
PROJECTS = [
    dict(slug="dialiva", title="Klinik Utama Dialiva Istimewa", sector="Healthcare", colour="#1a63d8",
         logo="logo-dialiva", cover="feed-dialiva",
         summary="Making healthcare feel more human through clear, warm and approachable content.",
         role="Social Media Officer", period="Apr 2026 – Dec 2026",
         scope=["Social media management", "Content strategy", "Campaign development", "Meta Ads"],
         results=[("873,000", "accounts reached in 8 months"), ("1,600+", "new Instagram followers"), ("200", "leads")],
         overview="An approachable social media presence for a Yogyakarta clinic, translating medical services into clear content that feels supportive rather than intimidating.",
         background="Klinik Utama Dialiva Istimewa serves patients seeking dependable healthcare with a close, personal touch. The audience needed trustworthy information while also wanting to feel reassured and understood.",
         objective="Make clinic services easier to understand and communicate that Dialiva is accessible, caring and relevant to everyday health needs.",
         challenge="Health information can quickly become formal or intimidating. The content needed to remain medically responsible while speaking naturally to the community.",
         approach="The “Sobat Dialiva” approach uses a warm, reassuring voice. Every post begins with a familiar patient need or everyday scenario, then moves into concise service information and a practical next step.",
         execution=["Instagram carousel concepts and service-promotion copy", "“Sobat Dialiva” video storyboards and voiceover scripts", "USG 4D promotional materials", "Dialiva Fun Run 2026 campaign assets", "Outdoor banners, flyers and other print design"],
         reels=[("Short video", "reel-dialiva")], sheets=[("Health education carousels", "edu-dialiva")]),
    dict(slug="rs-sedayu", title="RS Sedayu General Hospital", sector="Healthcare", colour="#0c7a70",
         logo="logo-rs-sedayu", cover="feed-sedayu",
         summary="Content planning and social communication for a general hospital.",
         role="Digital Marketing Staff", period="Jul 2025 – Jan 2026",
         scope=["Social media management", "Content strategy", "Meta Ads"],
         results=[("1,200+", "new Instagram followers"), ("55,000", "accounts reached in 3 months")],
         objective="Communicate services and health education clearly to patients and families.",
         challenge="Many services and audiences share one set of channels.",
         approach="Content pillars that separate education, services and announcements.",
         execution=["Monthly content calendar", "Health education posts", "Service announcements", "Banners, flyers and other print design"],
         reels=[("Short video", "reel-sedayu")], sheets=[("Health education carousels", "edu-sedayu")]),
    dict(slug="komodo", title="Komodo Capital Partners", sector="Property", colour="#1b2a63",
         logo="logo-komodo", cover="feed-komodo",
         summary="Social media for three brands at once: villas, property and mini soccer.",
         role="Social Media Specialist", period="Nov 2024 – Feb 2025",
         scope=["Digital marketing", "Content strategy", "Social media management", "Meta Ads"],
         results=[("1,600+", "followers for BnBali Villa Management"), ("50+", "bilingual content pieces"), ("3", "brands managed in parallel")],
         objective="Build an audience and present each brand with a consistent identity.",
         challenge="Property content easily becomes a list of listings.",
         approach="Pair property features with the experience of staying or investing there.",
         execution=["Content planning and audience management for three brands", "Feeds, carousels and reels in Indonesian and English", "Meta Ads campaigns within a set budget"],
         reels=[("BnBali Villa Management", "reel-komodo1"), ("Seririt Property Development", "reel-komodo2"), ("FC Mini Soccer", "reel-komodo3")]),
    dict(slug="jejamuran", title="Jejamuran", sector="Food & venue", colour="#a8500f",
         logo="logo-jejamuran", cover="feed-jejamuran", summary="Social media content for a mushroom restaurant.",
         scope=["Social media management"],
         objective="Make the menu and dining experience appealing to prospective visitors.",
         challenge="Keeping food content fresh while staying recognisable.",
         approach="Mix the dishes, the atmosphere and stories about mushrooms.",
         reels=[("Short video", "reel-jejamuran")]),
    dict(slug="bulak-senthe", title="Bulak Senthe", sector="Food & venue", colour="#c9330c",
         logo="logo-bulak-senthe", cover="feed-bulak", summary="Social media content for a venue and dining destination.",
         scope=["Social media management"],
         objective="Show the place as a setting for visits and celebrations.",
         challenge="Speaking to both casual visitors and event planners.",
         approach="Lead with the atmosphere, then give practical information.",
         reels=[("Short video", "reel-bulak")]),
    dict(slug="info-jerman", title="Info Jerman", sector="Education", colour="#a80f22",
         logo="logo-info-jerman", cover="feed-otca", summary="Content about learning German and opportunities in Germany.",
         role="Content Planner Intern, OTCA", period="Feb 2023 – May 2023",
         scope=["Social media management", "Content planning"],
         objective="Turn detailed information into content people save and share.",
         challenge="Dense topics lose readers quickly.",
         approach="One question per post, answered in plain steps.",
         execution=["Topic research and content planning", "Coordinating the @info.jerman social media team"],
         reels=[("Short video", "reel-otca")]),
    dict(slug="domainesia", title="DomaiNesia", sector="Technology", colour="#0878b5",
         logo="logo-domainesia", cover="feed-domain", summary="Social media content for a web hosting brand.",
         role="Social Media Specialist Intern", period="Jul 2024 – Oct 2024",
         scope=["Social media management", "Content planning"],
         objective="Make hosting and domain topics easy to follow.",
         challenge="Technical terms can put people off.",
         approach="Explain one idea at a time with clear visuals.",
         execution=["Topic research and planning for X (Twitter) and Instagram", "Content planning for the Nevaweb Instagram account", "On-camera talent for DomaiNesia videos"],
         reels=[("Short video", "reel-domain")]),
    dict(slug="nevacloud", title="Nevacloud", sector="Technology", colour="#c4470a",
         logo="logo-nevacloud", cover="feed-nevacloud", summary="Social media content for a cloud server provider for developers.",
         role="Digital Marketing Intern", period="Apr 2024 – Jul 2024",
         scope=["Social media management", "Content planning"],
         objective="Make cloud products relevant to developers.",
         challenge="Turning technical features into practical benefits.",
         approach="Start from a developer's problem and use simple analogies.",
         execution=["Topic research and planning for X (Twitter) and Instagram"],
         reels=[("Short video", "reel-nevacloud")]),
    dict(slug="nevacloud-blog", title="Nevacloud Blog", sector="Technology", colour="#3a2418",
         logo="logo-nevacloud", cover="../work/nevacloud-blog", small=True, summary="Articles for the Nevacloud blog, including topics on DDoS attacks.",
         role="Digital Marketing Intern", period="Apr 2024 – Jul 2024", scope=["Content writing"],
         results=[("10+", "blog articles published")],
         objective="Explain cloud and security topics to readers searching for answers.",
         challenge="Staying accurate while remaining readable.",
         approach="Clear structure, plain explanations and practical steps."),
]

# ---------------------------------------------------------------- home page
# covers gliding across the hero; keep an even number so the staggered loop stays seamless
HERO_REELS = ["reel-dialiva-1", "reel-komodo1-3", "reel-otca-1", "reel-komodo1-2", "reel-sedayu-1", "reel-jejamuran-3",
              "reel-komodo3-2", "reel-bulak-2", "reel-domain-2", "reel-komodo2-1", "reel-nevacloud-1", "reel-dialiva-3",
              "reel-komodo1-1", "reel-sedayu-3", "reel-jejamuran-2", "reel-otca-2", "reel-komodo3-3", "reel-bulak-3",
              "reel-komodo2-2", "reel-sedayu-2"]
STATS = [("873,000", "accounts reached for Klinik Dialiva in 8 months"),
         ("1,600+", "followers gained for Klinik Dialiva"),
         ("1,200+", "followers gained for RS Sedayu"),
         ("50+", "bilingual pieces for Komodo Capital Partners")]
SERVICES = [("Social media strategy", "Goals, audiences, platforms and a voice that fits the brand."),
            ("Content planning", "Pillars and calendars that keep publishing consistent."),
            ("Digital marketing", "Organic and paid activity that leads people to take action."),
            ("Creative campaigns", "One clear idea, carried across every format."),
            ("Copywriting", "Bilingual writing in Indonesian and English that sounds human."),
            ("Performance analysis", "Reading the numbers and deciding what to change next.")]
STEPS = [("Discover", "Understanding the brand, audience and objectives."),
         ("Strategize", "Developing content direction and communication strategy."),
         ("Create", "Turning concepts into engaging digital content."),
         ("Optimize", "Evaluating performance and improving results.")]
TOOLS = ["Meta Ads Manager", "Adobe Photoshop", "Adobe Illustrator", "Adobe Premiere Pro", "WordPress", "Microsoft Office"]
JOBS = [("Apr 2026 – Dec 2026", "Social Media Officer", "Klinik Utama Dialiva Istimewa", "Grew Instagram by 1,600+ followers, reached 873,000 accounts and brought in 200 leads in 8 months."),
        ("Jul 2025 – Jan 2026", "Digital Marketing Staff", "RS Sedayu General Hospital", "Gained 1,200+ followers and reached 55,000 accounts in three months."),
        ("Nov 2024 – Feb 2025", "Social Media Specialist", "Komodo Capital Partners", "Ran three brands in parallel and produced 50+ bilingual content pieces."),
        ("Jul 2024 – Oct 2024", "Social Media Specialist Intern", "DomaiNesia", "Researched and planned content for X (Twitter) and Instagram."),
        ("Apr 2024 – Jul 2024", "Digital Marketing Intern", "Nevacloud", "Planned social content and wrote 10+ blog articles."),
        ("May 2023 – Feb 2025", "Social Media Officer, freelance", "Jendela.id", "Managed client accounts, briefed the creative team and reported on content and ads."),
        ("Feb 2023 – May 2023", "Content Planner Intern", "One Third Consulting and Abroad (OTCA)", "Coordinated the @info.jerman social media team."),
        ("Sep 2021 – Jul 2022", "Social Media Specialist", "Darpaverse Picture", "Planned and produced social media content and Facebook ads."),
        ("Nov 2020 – Feb 2021", "Digital Marketing Intern", "PT GIT Solution", "Built a WordPress blog with SEO and managed Instagram content.")]
CONTACTS = [("email", "Email"), ("whatsapp", "WhatsApp"), ("instagram", "Instagram"), ("linkedin", "LinkedIn")]


TRAITS = ["Creative thinker", "Adaptable problem solver", "Detail-oriented", "Passionate about storytelling", "Growth-oriented mindset"]


# ---------------------------------------------------------------- templates
def num(n):
    """A figure that counts up from 0 when it scrolls into view."""
    return f'<span data-count="{n}">{n}</span>'


def hot(text):
    """Highlight the figures in an experience line."""
    return re.sub(r"(\d[\d,]*\+?(?: followers| accounts| leads| bilingual content pieces| blog articles))", r"<mark>\1</mark>", e(text))


def img(name, alt, w, h, root="", lazy=True, cls=""):
    return (f'<img src="{root}{IMG}{name}.webp" alt="{e(alt)}" width="{w}" height="{h}"'
            f'{" class=" + chr(34) + cls + chr(34) if cls else ""}{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""} decoding="async">'
            ).replace("assets/img/../", "assets/")


def cover(p, root="", lazy=True):
    alt = "Nevacloud blog home page" if p.get("small") else f'Instagram feed designed for {p["title"]}'
    w, h = (224, 162) if p.get("small") else (1555, 1023) if p["slug"] == "komodo" else (1259, 965)
    return img(p["cover"], alt, w, h, root, lazy, "small" if p.get("small") else "")


def page(title, desc, body, root="", cls=""):
    home = "../index.html" if root else ""
    nav = "".join(f'<a href="{home}#{i}">{n}</a>' for i, n in
                  [("works", "Work"), ("expertise", "Services"), ("experience", "Experience"), ("about", "About")])
    icon = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23315BFF'/%3E%3Cpath d='M7 24V8h4l5 8 5-8h4v16h-4v-9l-5 8-5-8v9z' fill='%23fff'/%3E%3C/svg%3E"
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<meta name="theme-color" content="#315BFF"><link rel="icon" href="{icon}">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Instrument+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{root}assets/style.css"></head>
<body data-root="{root}" class="{cls}">
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><nav class="wrap" aria-label="Main"><a class="logo" href="{home or "#home"}">Mada</a>
<button class="menu" type="button" aria-expanded="false" aria-controls="links">Menu</button>
<div class="links" id="links">{nav}<a class="btn" href="{home}#contact">Contact</a></div></nav></header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><span>Antonius Krismada Wahyuanta</span><span>Designed with curiosity. Created with purpose.</span><a href="#main">Back to top</a></div></footer>
<script src="{root}assets/config.js"></script><script src="{root}assets/main.js"></script>
</body></html>'''


def card(p, i):
    size = "lead" if i == 0 else "half" if i < 3 else ""
    res = f'<p class="result"><b>{num(p["results"][0][0])}</b> {e(p["results"][0][1])}</p>' if i < 3 else ""
    return f'''<a class="work {size}" data-cat="{e(p["sector"])}" style="--c:{p["colour"]}" href="work/{p["slug"]}.html">
<div class="text"><small>{e(p["sector"])}</small><h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p>{res}</div>
<div class="pic">{cover(p)}</div></a>'''


def home():
    sectors = list(dict.fromkeys(p["sector"] for p in PROJECTS))
    count = lambda s: sum(p["sector"] == s for p in PROJECTS)
    filters = f'<button type="button" data-f="All" aria-pressed="true">All <i>{len(PROJECTS)}</i></button>' + "".join(
        f'<button type="button" data-f="{e(s)}" aria-pressed="false">{e(s)} <i>{count(s)}</i></button>' for s in sectors)
    logos = "".join(f'<li>{img(p["logo"], p["title"], 160, 64)}</li>' for p in PROJECTS if not p.get("small"))
    return f'''<section id="home" class="hero"><div class="wrap">
<h1>Turning ideas into meaningful digital experiences.</h1>
<div class="intro"><p>I'm Mada, a digital marketing and creative content specialist in Yogyakarta. I connect brands and audiences through strategy, storytelling and creativity.</p>
<div class="ctas"><a class="btn white" href="#works">Explore my work</a><a class="btn line" data-cv href="assets/work/CV-Antonius-Krismada-Wahyuanta.pdf" download>Download CV</a></div></div></div>
<div class="wall"><div class="track" role="img" aria-label="Video covers from recent projects">{"".join(img(r, "", 467, 733, lazy=False) for r in HERO_REELS * 2)}</div>
<button type="button" class="pause" aria-pressed="false" aria-label="Pause the moving covers"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M8 5v14M16 5v14"/><path class="i-play" d="M8 5l11 7-11 7z"/></svg></button></div></section>
<section class="stats" aria-label="Results"><dl class="wrap">{"".join(f"<div><dt>{e(t)}</dt><dd>{num(n)}</dd></div>" for n, t in STATS)}</dl></section>
<section id="works"><div class="wrap"><div class="head"><h2>Selected work</h2><p>Nine projects across healthcare, property, food, education and technology.</p></div>
<div class="filters" role="group" aria-label="Filter projects by industry">{filters}</div>
<div class="works" aria-live="polite">{"".join(card(p, i) for i, p in enumerate(PROJECTS))}</div></div></section>
<section class="brands"><div class="wrap"><h2>Brands I've created content for</h2><ul class="logos">{logos}</ul></div></section>
<section id="expertise" class="dark"><div class="wrap"><div class="head"><h2>From the first question to the monthly report</h2></div>
<div class="services">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in SERVICES)}</div>
<h3 class="sub">How a project runs</h3><ol class="steps">{"".join(f"<li><b>{t}</b><p>{d}</p></li>" for t, d in STEPS)}</ol></div></section>
<section id="experience"><div class="wrap"><div class="head"><h2>Where I've worked</h2></div>
<ol class="jobs">{"".join(f"<li><span>{d}</span><div><h3>{e(r)}</h3><p>{e(c)}</p></div><p>{hot(t)}</p></li>" for d, r, c, t in JOBS)}</ol></div></section>
<section id="about" class="about"><div class="wrap split"><div><h2>A little about me</h2><div class="photo" data-portrait hidden></div><ul class="traits">{"".join(f"<li>{t}</li>" for t in TRAITS)}</ul></div>
<div><p class="big">A Management graduate who likes finding the story that makes a brand worth listening to.</p>
<p>My experience covers digital marketing, social media management, creative content production and brand communication, across healthcare, hospitality, education, design and technology.</p>
<dl class="facts"><div><dt>Education</dt><dd>Management, Universitas Sanata Dharma, 2018 – 2023</dd></div>
<div><dt>Training</dt><dd>Digital marketing at RevoU and Harisenin, data visualisation at Dicoding</dd></div>
<div><dt>Tools</dt><dd>{", ".join(TOOLS)}</dd></div><div><dt>Languages</dt><dd>Indonesian and English</dd></div></dl></div></div></section>
<section id="contact" class="contact"><div class="wrap"><div><h2>Have a project in mind?</h2>
<p>Whether it's a creative collaboration, a new opportunity or an interesting project, I'd love to hear from you.</p>
<a class="btn white" data-cv href="assets/work/CV-Antonius-Krismada-Wahyuanta.pdf" download>Download CV</a></div>
<div class="channels">{"".join(f'<a data-contact="{k}"><small>{n}</small><span></span></a>' for k, n in CONTACTS)}</div></div></section>'''


def case(p, nxt):
    r = "../"
    shot = lambda name, cap, w, h: f'<button type="button" class="shot" data-cap="{e(cap.split(", cover")[0])}" aria-label="Enlarge: {e(cap)}">{img(name, cap, w, h, r)}</button>'
    meta = [(k, p[v]) for k, v in [("Role", "role"), ("Period", "period"), ("Industry", "sector")] if p.get(v)] + [("Scope", ", ".join(p["scope"]))]
    results = f'<section class="stats"><dl class="wrap">{"".join(f"<div><dt>{e(t)}</dt><dd>{num(n)}</dd></div>" for n, t in p["results"])}</dl></section>' if p.get("results") else ""
    blocks = [(h, f"<p>{e(p[k])}</p>") for h, k in [("Overview", "overview"), ("The brand", "background"), ("Objective", "objective"), ("Challenge", "challenge"), ("Approach", "approach")] if p.get(k)]
    if p.get("execution"):
        blocks.append(("What I made", "<ul>" + "".join(f"<li>{e(x)}</li>" for x in p["execution"]) + "</ul>"))
    gallery = "".join(f'<div class="set"><h3>{e(t)}</h3><div class="reels">{"".join(shot(f"{n}-{i}", f"{t}, cover {i}", 467, 733) for i in (1, 2, 3))}</div></div>' for t, n in p.get("reels", []))
    gallery += "".join(f'<div class="set"><h3>{e(t)}</h3>{shot(n, t, 1231, 1035)}</div>' for t, n in p.get("sheets", []))
    gallery = f'<section class="gallery"><div class="wrap"><h2>Selected pieces</h2>{gallery}</div></section>' if gallery else ""
    return f'''<section class="case" style="--c:{p["colour"]}"><div class="wrap"><a class="back" href="../index.html#works">← All work</a>
<div class="split"><h1>{e(p["title"])}</h1><div><p class="big">{e(p["summary"])}</p></div></div>
<dl class="meta">{"".join(f"<div><dt>{k}</dt><dd>{e(v)}</dd></div>" for k, v in meta)}</dl>
<div class="pic">{cover(p, r, False)}</div></div></section>
{results}
<section class="story"><div class="wrap split"><div class="mark">{img(p["logo"], p["title"] + " logo", 220, 120, r)}</div><div>{"".join(f"<div><h3>{h}</h3>{b}</div>" for h, b in blocks)}</div></div></section>
{gallery}
<a class="next" style="--c:{nxt["colour"]}" href="{nxt["slug"]}.html"><div class="wrap"><span>Next project</span><h2>{e(nxt["title"])}</h2></div></a>
<dialog class="viewer" aria-label="Image viewer"><div class="bar"><p><b id="cap"></b><span id="pos" aria-live="polite"></span></p>
<button type="button" id="close" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
<div class="stage"><button type="button" id="prev" aria-label="Previous image"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
<button type="button" id="next" aria-label="Next image"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div></dialog>'''


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs("work", exist_ok=True)
    write("index.html", page("Mada – Digital Marketing & Creative Content Specialist",
                             "Portfolio of Antonius Krismada Wahyuanta (Mada), digital marketing and creative content specialist in Yogyakarta.", home()))
    for n, p in enumerate(PROJECTS):
        write(f'work/{p["slug"]}.html', page(f'{p["title"]} – Case study by Mada', p["summary"], case(p, PROJECTS[(n + 1) % len(PROJECTS)]), "../", "sub-page"))
    write("robots.txt", "User-agent: *\nAllow: /\n")
