"""Edit the data below, then run: python3 build.py  (regenerates index.html and work/*.html)"""
import os, html
e = html.escape
def todo(t): return f'<span class="todo">[{t}]</span>'

SM,CS,CD,CP,DM = "Social Media Management","Content Strategy","Creative Direction","Campaign Development","Digital Marketing"
# slug, title, industry, categories, background colour, foreground, word, summary, objective, challenge, approach, execution, deliverables
P = [('dialiva', 'Klinik Utama Dialiva Istimewa', 'Healthcare & Medical', ['Social Media Management', 'Content Strategy', 'Campaign Development'], '#315BFF', '#FFFFFF', 'Dialiva', 'Warm, human health content for a clinic in Yogyakarta.', 'Make clinic services easy to understand and make the clinic feel approachable.', 'Health information can sound formal and distant.', 'A humanist Indonesian voice that leads with relatable stories before medical detail.', ['Instagram carousels and service promotion captions', 'Video storyboard and voiceover in the “Sobat Dialiva” voice', 'Dialiva Fun Run 2026 campaign assets and web tools'], ['Social feed', 'USG 4D promo flyer', 'Fun Run 2026 kit']), ('rs-sedayu', 'RS Sedayu General Hospital', 'Healthcare & Medical', ['Social Media Management', 'Content Strategy'], '#E8E8E5', '#171717', 'Sedayu', 'Content planning and social communication for a general hospital.', 'Communicate services and health education clearly to patients and families.', 'Many services and audiences share one set of channels.', 'Content pillars that separate education, services and announcements.', ['Monthly content calendar', 'Health education posts', 'Service announcements'], ['Feed system', 'Education carousel', 'Story templates']), ('komodo', 'Komodo Capital Partners', 'Hospitality & Property', ['Digital Marketing', 'Content Strategy', 'Social Media Management'], '#171717', '#F7F7F5', 'Komodo', 'Digital presence for a hospitality and property business.', 'Build an audience and present properties with a consistent identity.', 'Property content easily becomes a list of listings.', 'Pair property features with the experience of staying or investing there.', ['Content planning', 'Social media publishing', 'Performance review'], ['Brand feed', 'Property highlight', 'Report layout']), ('jendela', 'Jendela Creative Agency', 'Creative Agency', ['Creative Direction', 'Campaign Development'], '#2440c9', '#FFFFFF', 'Jendela', 'Campaign ideas and creative content for agency clients.', 'Turn client briefs into clear concepts and finished content.', 'Switching between brands and voices on tight timelines.', 'A short concept line first, then formats built from it.', ['Campaign concepts', 'Copywriting', 'Content production coordination'], ['Concept board', 'Campaign key visual', 'Social adaptations']), ('jejamuran', 'Instagram Jejamuran', 'Food & Beverage', ['Social Media Management'], '#000000', '#FFFFFF', 'Jejamuran', 'Social media content for a mushroom restaurant.', 'Make the menu and dining experience appealing to prospective visitors.', 'Keeping food content fresh while staying recognisable.', 'Mix the dishes, the atmosphere and stories about mushrooms.', ['Social media content'], ['Instagram feed', 'Content design', 'Highlight covers']), ('bulak-senthe', 'Instagram Bulak Senthe', 'Events & Venue', ['Social Media Management'], '#000000', '#FFFFFF', 'Bulak Senthe', 'Social media content for a venue and dining destination.', 'Show the place as a setting for visits and celebrations.', 'Speaking to both casual visitors and event planners.', 'Lead with the atmosphere, then give practical information.', ['Social media content'], ['Instagram feed', 'Content design', 'Highlight covers']), ('marisini', 'Instagram Marisini Coffee', 'Food & Beverage', ['Social Media Management'], '#000000', '#FFFFFF', 'Marisini', 'Social media content for a coffee shop.', 'Give people a reason to visit.', 'Standing out among many coffee shops.', 'Show the place and the people in a relaxed tone.', ['Social media content'], ['Instagram feed', 'Content design', 'Highlight covers']), ('info-jerman', 'Instagram Info Jerman', 'Education', ['Social Media Management'], '#000000', '#FFFFFF', 'info.jerman', 'Social media content about learning German and opportunities in Germany.', 'Turn detailed information into content people save and share.', 'Dense topics lose readers quickly.', 'One question per post, answered in plain steps.', ['Social media content'], ['Instagram feed', 'Content design', 'Highlight covers']), ('domainesia', 'Instagram DomaiNesia', 'Technology', ['Social Media Management'], '#000000', '#FFFFFF', 'DomaiNesia', 'Social media content for a web hosting brand.', 'Make hosting and domain topics easy to follow.', 'Technical terms can put people off.', 'Explain one idea at a time with clear visuals.', ['Social media content'], ['Instagram feed', 'Content design', 'Highlight covers']), ('nevacloud', 'Instagram Nevacloud', 'Technology', ['Social Media Management'], '#000000', '#FFFFFF', 'Nevacloud', 'Social media content for a cloud server provider for developers.', 'Make cloud products relevant to developers.', 'Turning technical features into practical benefits.', "Start from a developer's problem and use simple analogies.", ['Social media content'], ['Instagram feed', 'Content design', 'Highlight covers']), ('nevacloud-blog', 'Blog Nevacloud', 'Technology', ['Content Writing'], '#000000', '#FFFFFF', 'Nevacloud', 'Articles for the Nevacloud blog, including topics on DDoS attacks.', 'Explain cloud and security topics to readers searching for answers.', 'Staying accurate while remaining readable.', 'Clear structure, plain explanations and practical steps.', ['Blog articles'], ['Blog page', 'Article layout', 'Header illustration'])]

def art(p, i=0, label="", root=""):
    slug,title,*_ = p; bg,fg,word = p[4],p[5],p[6]
    if i==0 and os.path.exists(f"assets/work/{slug}.webp"):
        return f'<div class="art shot" data-art="{slug}" data-i="0" data-alt="{e(label or title)}"><img src="{root}assets/work/{slug}.webp" alt="{e(label or title)}" width="224" height="162" loading="lazy"></div>'
    return f'<div class="art" style="--bg:{bg};--fg:{fg}" data-art="{slug}" data-i="{i}" data-alt="{e(label or title)}" role="img" aria-label="Placeholder preview for {e(title)}"><div class="grid9">{"<i></i>"*9}</div><span class="word">{e(word)}</span></div>'

def page(title, desc, body, root=""):
    home = root + "index.html" if root else ""
    nav = "".join(f'<a href="{home}#{i}">{n}</a>' for i,n in [("home","Home"),("about","About"),("expertise","Expertise"),("works","Works"),("experience","Experience"),("contact","Contact")])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Instrument+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{root}assets/style.css"></head>
<body data-root="{root}">
<header class="nav wrap"><nav aria-label="Main"><a class="logo" href="{home}#home">Mada<i>.</i></a><div class="links">{nav}</div><button class="menu" aria-expanded="false">Menu</button></nav></header>
<main>{body}</main>
<footer class="wrap">Designed with curiosity. Created with purpose.</footer>
<script src="{root}assets/config.js"></script><script src="{root}assets/main.js"></script>
</body></html>'''

services = [("Social Media Strategy","Goals, audiences, platforms and a voice that fits the brand."),
("Content Planning & Development","Pillars and calendars that keep publishing consistent."),
("Digital Marketing","Organic and paid activity that leads people to take action."),
("Creative Campaign Development","One clear idea, carried across every format."),
("Copywriting & Brand Communication","Bilingual writing in Indonesian and English that sounds human."),
("Social Media Performance Analysis","Reading the numbers and deciding what to change next.")]
jobs = [("Klinik Utama Dialiva Istimewa","Healthcare",["Plan and produce social media content","Write campaign copy and video scripts","Design promotional materials"]),
("RS Sedayu General Hospital","Healthcare",["Plan health and service content","Support brand communication"]),
("Komodo Capital Partners","Hospitality & property",["Manage digital and social content","Review content performance"]),
("Jendela Creative Agency","Creative agency",["Develop campaign concepts","Produce content for client brands"]),
("PT GIT Solution","Technology",["Create technology content","Support digital marketing"])]
steps = [("Discover","Understanding the brand, audience, and objectives."),("Strategize","Developing content direction and communication strategy."),("Create","Turning concepts into engaging digital content."),("Optimize","Evaluating performance and improving results.")]

cards = "".join(f'<article class="card"><span>{i:02}</span><h3>{e(t)}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(services,1))
works = "".join(f'<article class="work" data-cat="{"|".join(p[3])}"><a href="work/{p[0]}.html"><div class="thumb">{art(p)}</div><div class="tags"><span>{e(p[2])}</span>{"".join(f"<span>{c}</span>" for c in p[3])}</div><h3>{e(p[1])}</h3><p>{e(p[7])}</p></a></article>' for p in P)
filters = "".join(f'<button type="button" data-f="{f}" aria-pressed="{str(f=="All").lower()}">{f}</button>' for f in ["All",SM,CS,CD,CP,DM,"Content Writing"])
timeline = "".join(f'<li><div><h3>{e(n)}</h3><p>{s}<br>{todo("start – end date")}</p></div><span class="dot" aria-hidden="true"></span><div><h3>{todo("job title")}</h3><ul>{"".join(f"<li style=\'display:list-item\'>{r}</li>" for r in rs)}</ul><p>Key achievement: {todo("add a measurable result")}</p></div></li>' for n,s,rs in jobs)
procs = "".join(f'<button type="button" class="step" aria-expanded="{str(i==1).lower()}"><b>{i:02}</b><span><h3>{t}</h3><p>{d}</p></span></button>' for i,(t,d) in enumerate(steps,1))
channels = "".join(f'<div class="channel" data-contact="{k}"><small>{n}</small><span>{todo("add "+n)}</span></div>' for k,n in [("email","Email"),("linkedin","LinkedIn"),("instagram","Instagram"),("whatsapp","WhatsApp")])
band = "".join(f"{w} &nbsp;✦&nbsp; " for w in ["Social strategy","Content planning","Campaigns","Copywriting","Brand communication","Performance analysis"])*2

index = f'''
<section id="home" class="hero"><div class="wrap">
 <p class="status rise"><b></b>Available for Creative Opportunities</p>
 <h1 class="rise">Turning Ideas Into Meaningful <em>Digital Experiences.</em></h1>
 <div class="stage">
  <aside><p>I'm Mada, a Digital Marketing &amp; Creative Content Specialist passionate about building meaningful connections between brands and audiences through strategy, storytelling, and creativity.</p></aside>
  <div class="portrait" data-portrait><div class="arc"></div><span class="mono" aria-hidden="true">M.</span>
   <div class="ctas"><a class="btn solid" href="#works">Explore My Work</a><a class="btn" href="#contact">Let's Connect</a></div></div>
  <aside><span class="big" data-count="50" data-suffix="+">50+</span><p>bilingual content pieces<br>Based in Yogyakarta, Indonesia</p></aside>
 </div></div>
 <div class="name">Antonius Krismada Wahyuanta</div>
 <a class="scroll" href="#about">Scroll to explore ↓</a>
</section>
<section id="about"><div class="wrap split">
 <div class="photo" data-portrait><span>Your photo<br><small>set “portrait” in config.js</small></span></div>
 <div><h2>A Little <em>About Me.</em></h2><p class="lead" style="margin-top:28px">A Management graduate who likes finding the story that makes a brand <mark>worth listening to</mark>.</p>
 <p>My experience covers <mark>digital marketing</mark>, <mark>social media management</mark>, <mark>creative content production</mark> and <mark>brand communication</mark>, across healthcare, hospitality, education, design and technology.</p>
 <ul class="traits"><li>Creative thinker</li><li>Adaptable problem solver</li><li>Detail-oriented</li><li>Passionate about storytelling</li><li>Growth-oriented mindset</li></ul></div>
</div></section>
<section id="expertise" class="dark"><div class="wrap"><div class="head"><h2>Expertise &amp; <em style="color:#8da3ff">Services</em></h2><p>From the first audience question to the monthly report.</p></div><div class="cards">{cards}</div></div></section>
<section id="works"><div class="wrap"><div class="head"><h2>Selected <em>Works</em></h2><p>Eleven projects across healthcare, hospitality, education, creative, food and beverage, events and technology.</p></div><div class="filters" role="group" aria-label="Filter projects">{filters}</div><div class="works">{works}</div></div></section>
<div class="bandwrap" aria-hidden="true"><div class="band"><div>{band}</div></div></div>
<section id="experience"><div class="wrap"><div class="head"><h2>Where I've <em>Worked</em></h2></div><ol class="timeline">{timeline}</ol></div></section>
<section id="impact" class="impact"><div class="wrap"><div class="head"><h2>Achievements<br>&amp; Impact</h2></div><div class="stats">
 <div><strong data-count="1600" data-suffix="+">1,600+</strong><p>Instagram followers gained through a property management project</p></div>
 <div><strong data-count="50" data-suffix="+">50+</strong><p>bilingual content pieces produced</p></div>
 <div><strong data-count="7">7</strong><p>industries with social media campaign execution</p></div>
</div></div></section>
<section id="process"><div class="wrap"><div class="head"><h2>From Strategy<br>to <em>Execution.</em></h2></div><div class="process">{procs}</div></div></section>
<section id="contact" class="contact"><div class="wrap"><h2>Have a Project <em>in Mind?</em></h2>
<p>Let's create something meaningful together. Whether it's a creative collaboration, a new opportunity, or an interesting project, I'd love to hear from you.</p>
<div class="channels">{channels}</div><button type="button" class="btn solid" id="cv">Download CV</button><p id="cvnote" role="status" style="margin:14px auto 0"></p></div></section>'''

os.makedirs("work", exist_ok=True)
open("index.html","w").write(page("Mada – Digital Marketing & Creative Content Specialist","Portfolio of Antonius Krismada Wahyuanta (Mada), digital marketing and creative content specialist in Yogyakarta.",index))

for n,p in enumerate(P):
    slug,title,ind,cats,_,_,_,summary,obj,chal,appr,ex,dels = p
    nxt = P[(n+1)%len(P)]
    block = lambda h,b: f'<div class="block"><h3>{h}</h3><div>{b}</div></div>'
    ul = lambda l: "<ul>"+"".join(f"<li>{e(x)}</li>" for x in l)+"</ul>"
    shots = "".join(f'<button type="button" aria-label="Enlarge {e(d)}">{art(p,i,d,"../")}<p>{e(d)}</p></button>' for i,d in enumerate(dels))
    body = f'''<div class="wrap">
<div class="case-hero"><a href="../index.html#works">← All works</a><h1>{e(title)}</h1><p class="lead">{e(summary)}</p>
<div class="tags"><span>{e(ind)}</span>{"".join(f"<span>{c}</span>" for c in cats)}</div>
<p class="note">Draft case study. Check the wording against what you actually did, fill the yellow fields, then delete this note.</p></div>
{art(p,0,root="../")}
<div style="padding-block:56px">
{block("Project overview", f"<p>{e(summary)}</p><p>My role: {todo('role')} · Period: {todo('dates')}</p>")}
{block("Brand background", todo("two or three sentences about the brand and its audience"))}
{block("Objectives and challenges", f"<p><b>Objective.</b> {e(obj)}</p><p><b>Challenge.</b> {e(chal)}</p>")}
{block("Strategy and creative approach", f"<p>{e(appr)}</p>")}
{block("Content execution", ul(ex))}
</div>
<div class="head" style="margin-bottom:20px"><h2>Visual deliverables</h2><div class="arrows"><button class="btn" id="prev" aria-label="Previous image">←</button><button class="btn" id="next" aria-label="Next image">→</button></div></div>
<div class="gallery" tabindex="0">{shots}</div>
<section><h2 style="margin-bottom:32px">Results</h2><div class="metrics">{"".join(f"<div><b>{todo('value')}</b>{m}</div>" for m in ["Reach","Engagement rate","Follower growth"])}</div></section>
<a class="block" href="{nxt[0]}.html"><span>Next project</span><h2>{e(nxt[1])} →</h2></a></div>
<dialog><div id="zoom"></div><button class="btn" id="close">Close</button></dialog>'''
    open(f"work/{slug}.html","w").write(page(f"{title} – Case study by Mada", summary, body, "../"))

open("robots.txt","w").write("User-agent: *\nAllow: /\n")
