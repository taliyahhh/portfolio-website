"""Builds the four process pages: a short dated log of what I did, then a reflection.
Run from this folder: python3 build_pages.py
Rules: short, first person, no fluff. Titles get Title Case via tools/titles.py."""
import html, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import titles

RESUME = "https://drive.google.com/file/d/1bd_ZmiNHnVtcSxHFkS7MbYG4A5ucGU3_/view?usp=sharing"
e = html.escape
TAG = {"Design": "d", "Tech": "t", "Business": "b", "Research": "r", "Product": "b"}


def shot(src, alt, cap=""):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    if src.endswith(".mp4"):
        poster = src[:-4] + "-poster.jpg"
        return f'<figure class="shot"><video src="{src}" poster="{poster}" autoplay loop muted playsinline preload="metadata" aria-label="{e(alt)}"></video>{c}</figure>'
    return f'<figure class="shot"><img src="{src}" alt="{e(alt)}" loading="lazy">{c}</figure>'


def num(b, s, src=""):
    return f'<div><b>{b}</b><span>{s}</span>' + (f'<small class="src">{src}</small>' if src else "") + "</div>"


def entry(it):
    tag = f'<span class="tag {TAG[it["tag"]]}">{it["tag"]}</span>' if it.get("tag") else ""
    body = "".join(f"<p>{x}</p>" for x in it.get("text", []))
    if it.get("nums"):
        body += '<div class="inline-nums">' + "".join(num(*n) for n in it["nums"]) + "</div>"
    if it.get("list"):
        body += "<ul>" + "".join(f"<li>{x}</li>" for x in it["list"]) + "</ul>"
    if it.get("src"):
        body += f'<p class="src">Source: {it["src"]}</p>'
    if it.get("img"):
        body += shot(*it["img"])
    if it.get("pair"):
        body += '<div class="shots">' + "".join(shot(*s) for s in it["pair"]) + "</div>"
    return f'''      <li>
        <div class="when">{it["when"]}{tag}</div>
        <h3>{it["title"]}</h3>
        {body}
      </li>
'''


import re as _re
def fill(t):
    m = _re.match(r"^An? (.+?) who feels (.+?) about (.+?) needs to (.+?), but (.+)\.$", t)
    assert m, t
    a, f, k, st, o = (f'<span class="blank">{x}</span>' for x in m.groups())
    return f"{t.split()[0]} {a} who feels {f} about {k} needs to {st}, but {o}."


def book_html(b):
    pages = b["pages"]
    thumbs = "".join(f'<button type="button" data-i="{i}" aria-label="Page {i+1}"><img src="{src}" alt="" loading="lazy"></button>' for i, src in enumerate(pages))
    import json as _json
    return f'''
  <section class="sect bookwrap" aria-labelledby="book-h">
    <h2 id="book-h">{b["title"]}</h2>
    <p class="book-hint">{b["hint"]}</p>
    <div class="book" id="book" data-pages='{_json.dumps(pages)}'>
      <div class="spread"><div class="slot l"><img alt=""></div><div class="slot r"><img alt=""></div></div>
      <div class="leaf" aria-hidden="true"><img class="f" alt=""><img class="b" alt=""></div>
      <button type="button" class="edge prev" aria-label="Previous page"></button>
      <button type="button" class="edge next" aria-label="Next page"></button>
    </div>
    <div class="book-ctrl"><button type="button" class="bprev" aria-label="Previous page">&larr;</button><span class="bcount" aria-live="polite"></span><button type="button" class="bnext" aria-label="Next page">&rarr;</button></div>
    <div class="book-thumbs">{thumbs}</div>
  </section>
<script src="book.js" defer></script>
'''


def page(p):
    meta = "".join(f"<li><span>{k}</span><b>{v}</b></li>" for k, v in p["meta"])
    links = "".join(f'<a class="{"main" if i == 0 else ""}" href="{u}" target="_blank" rel="noopener">{t} &nearr;</a>' for i, (t, u) in enumerate(p["links"]))
    nums = ('<div class="nums">' + "".join(num(*n) for n in p["nums"]) + "</div>") if p.get("nums") else ""
    video = ""
    if p.get("video"):
        vid, cap = p["video"]
        video = f'''    <div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{e(cap)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>
    <p class="video-cap">{cap}</p>
'''
    log = "".join(entry(it) for it in p["log"])
    book = book_html(p["book"]) if p.get("book") else ""
    back = p.get("back", "/#work")
    refl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["reflect"])
    evo = ""
    if p.get("evo"):
        items = "".join(f'<li><figure><img src="{src}" alt="{e(lab)}" loading="lazy"><figcaption><b>{lab}</b><span>{why}</span></figcaption></figure></li>' for src, lab, why in p["evo"])
        evo = f'''  <section class="sect evo" aria-labelledby="evo-h">
    <h2 id="evo-h">How It Changed</h2>
    <ol class="evo-row">{items}</ol>
  </section>
'''
    o = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["name"])} · Taliyah Harvey</title>
<meta name="description" content="Process and reflection: {e(p["desc"])}">
<link rel="icon" type="image/png" href="../assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap">
<link rel="stylesheet" href="process.css">
</head>
<body>
<header class="top">
  <div class="bar">
    <a class="mark" href="/" aria-label="Taliyah Harvey, home"><b>tj</b> <span>Taliyah Harvey</span></a>
    <nav aria-label="Site">
      <a href="/#work">Work</a>
      <a href="/#about">About</a>
      <a href="/#contact">Contact</a>
      <a href="{RESUME}" target="_blank" rel="noopener">Resume</a>
    </nav>
  </div>
</header>

<main class="col">
  <section class="head">
    <a class="back" href="{back}">&larr; {p.get("backlabel", "All work")}</a>
    <p class="kick">{p["when"]}</p>
    <h1>{e(p["name"])}</h1>
    <p class="plabel">Problem statement</p>
    <p class="sub">{fill(p["sub"])}</p>
    <ul class="meta">{meta}</ul>
    {f'<div class="links">{links}</div>' if links else ''}
{p.get("hero", "")}    {nums}
{video}  </section>
{book}
  <section class="sect" aria-labelledby="how-h">
    <h2 id="how-h">How it went</h2>
    <ol class="log">
{log}    </ol>
  </section>
{evo}
{f'''  <section class="reflect" aria-labelledby="look-h">
    <h2 id="look-h">Looking back</h2>
    <dl>{refl}</dl>
  </section>
''' if refl else ""}
  <a class="nextp" href="{p["next"][0]}"><span><small>{p.get("nextlabel", "Next project")}</small><b>{p["next"][1]}</b></span><span class="go" aria-hidden="true">&rarr;</span></a>
</main>

<footer><div class="bar"><span>Taliyah Harvey</span><span>{p["foot"]}</span></div></footer>
</body>
</html>
'''
    assert "—" not in o, p["slug"]
    path = p["slug"] + ".html"
    open(path, "w").write(o)
    titles.run(path)
    print("wrote", path)


BART = dict(
    slug="karls-friend-bart", name="Karl's Friend Bart", when="Oct 2026",
    desc="an interactive BART map that keeps the official look and shows what's actually running.",
    sub="A BART rider who feels confused about the map needs to see where their train is actually going, but the official map is a still picture of every line at once.",
    meta=[("Role", "Design and front end"), ("Team", "Solo")],
    links=[("Try the live map", "https://taliyahhh.github.io/bart-revamp/"), ("Code", "https://github.com/taliyahhh/bart-revamp")],
    nums=[("5 days", "idea to live site"), ("Live", "trains from BART's API")],
    log=[
        dict(when="Oct 24", tag="Research", title="Same Map, All Day",
             text=["BART's map shows every line at once, all day. After 9pm the Red and Green lines stop running, and the map still shows them.",
                   "Even if you grew up on BART, you still have to stop and decode it. The map isn't wrong. It just doesn't move."]),
        dict(when="Oct 24", tag="Design", title="Fogline",
             text=["My first version was a dark custom map I called Fogline. It looked good. It also didn't look like BART at all, and BART's map is the one people already know how to read."],
             img=("img/bart-v1-fogline.jpg", "Fogline, my first version", "It looked good, but it didn't look like BART, and BART's map is the one people already know how to read.")),
        dict(when="Oct 24", tag="Design", title="Back to the Official Map",
             text=["So I rebuilt the official one. Same colors, same layout. Then I added a trip planner and the screen got crowded fast."],
             img=("img/bart-v2-official.jpg", "The official layout with a Plan a Trip box", "Back to the real colors and layout. The trip planner made the screen crowded.")),
        dict(when="Oct 24", tag="Product", title="Cut the Trip Planner",
             text=["Google Maps already plans trips. Mine was just more stuff on the screen, so it went. The line controls moved to a bar at the bottom, where your thumb already is."],
             img=("img/bart-v3-bottombar.jpg", "Line controls in a bottom bar", "Google Maps already plans trips, so mine went. Line controls sit at the bottom, where your thumb is.")),
        dict(when="Oct 28", tag="Tech", title="Live Trains and Evening Service",
             text=["Little trains move along the map using BART's live departures. At 9pm the site switches to evening service on its own, goes dark, and marks Red and Green as off tonight."],
             pair=[("img/bart-v4-final-day.jpg", "Day service", "Day: little trains move on BART's live departures."), ("img/bart-v4-final-evening.jpg", "Evening service", "After 9pm: evening service on its own, with Red and Green marked off tonight.")]),
    ],
    evo=[("img/bart-v1-fogline.jpg", "Fogline", "My own dark map. It didn't look like BART."),
         ("img/bart-v2-official.jpg", "The Official Map", "Familiar again, but the trip planner crowded it."),
         ("img/bart-v3-bottombar.jpg", "Bottom Bar", "Trip planner cut. Controls moved under your thumb."),
         ("img/bart-v4-final-day.jpg", "Live Trains", "Live departures, plus evening service after 9pm.")],
    reflect=[("What worked", "The design. It's a little more polished than BART's original site."),
             ("What I'd do differently", "Talk to the people who ride it every day, especially first-timers, older riders and people who don't use much tech, and ask where the map lets them down."),
             ("What's next", "Get it in front of people at BART, ask what they think is missing, and see if there's room to collaborate, even as a part-time contractor on the site.")],
    next=("fee-fi-fo-fund.html", "Fee Fi Fo Fund"),
    foot="Karl is what locals call SF's fog. A fan project, not affiliated with BART.",
)

FEE = dict(
    slug="fee-fi-fo-fund", name="Fee Fi Fo Fund", when="Oct 2026 · SVSD design challenge · Honorable mention",
    desc="a storytelling site that shows teens and young adults where their tax dollars go, by zip code.",
    sub="A teen who feels confused about where their paycheck goes needs to see how their taxes are spent, but government budgets are bland and hard to navigate.",
    meta=[("Role", "Design and development"), ("Team", '<a href="https://www.linkedin.com/in/chrstnlai/" target="_blank" rel="noopener">Christine Lai</a> and me')],
    links=[("Try it", "https://feefifo.fund"), ("Watch the video", "https://youtu.be/RaYq0kSAdkA"), ("Honorable mention", "https://svsdschool.github.io/competition/gallery/"), ("The challenge", "https://svsdschool.github.io/competition/"), ("Code", "https://github.com/taliyahhh/tax-site")],
    video=("RaYq0kSAdkA", "Our SVSD submission video, made by Christine Lai."),
    log=[
        dict(when="Oct 17", tag="Research", title="Why Do We Pay the Toll?",
             text=["Crossing the Bay Bridge, my friend asked why we pay a toll if our taxes already cover roads. I didn't know, and the budgets that would tell me were bland and hard to navigate.",
                   "SVSD asked for a storytelling project for a specific group. Ours was teens and young adults getting their first paychecks."]),
        dict(when="Oct 18", tag="Tech", title="Every Zip Code",
             text=["All 50 states and about 41,000 zip codes, at three levels:"],
             list=["Nation: federal spending, clearly marked", "State: your state's spending, plus the federal money it gets", "City or county: local budgets and services"],
             src="Census Bureau, 2022 Census of Governments; U.S. Treasury, Final Monthly Treasury Statement, FY2026"),
        dict(when="Oct 18", tag="Research", title="Maps I Looked At",
             text=["zipdecode lights up zip codes as you type. Climate Zones asks how your own city will feel. I wanted both: type your zip, and now it's about you."],
             pair=[("img/fee-ref-zipdecode.jpg", "A US map of zip code dots", "zipdecode by Ben Fry"), ("img/fee-ref-climate.jpg", "Climate Zones world map", "Climate Zones by Derek Taylor, The Pudding")]),
        dict(when="Oct 18", tag="Design", title="Version 1: Boxes",
             text=["Every category in its own box. Accurate, and it read like a spreadsheet."],
             img=("img/fee-v1-res.jpg", "First version: a grid of boxed categories", "Accurate, but it read like a spreadsheet.")),
        dict(when="Oct 18", tag="Design", title="Version 2: Floating",
             text=["Objects floating around the page, sized by how much money went there. I also added psychedelic animations. They lasted about a day."],
             img=("img/fee-v2-res.jpg", "Second version: floating objects sized by spending", "Sized by spending. The psychedelic animations lasted about a day.")),
        dict(when="Oct 19", tag="Design", title="Version 3: File Folders",
             text=["Hand lettering and folders for Nation, State and City."],
             img=("img/fee-v3-res.jpg", "Third version: hand-lettered file folders", "Hand lettering and folders for Nation, State and City.")),
        dict(when="Oct 21", tag="Product", title="Out of $100",
             text=["Nobody can picture $1.7 trillion. Everybody can picture $100. So every number became dollars out of $100, and the story makes you the main character."],
             src="$1.7 trillion is federal Social Security spending. U.S. Treasury, Final Monthly Treasury Statement, FY2026",
             img=("img/fee-v4-res.jpg", "Final version with a $100 strip", "Everything in dollars out of $100, because nobody can picture $1.7 trillion.")),
        dict(when="Oct 21", tag="Product", title="Now What?",
             text=["Knowing where it went is half of it. The Footprint page is the other half: find your representatives, register to vote, get free tax help, show up to a budget hearing."]),
        dict(when="Oct 22", tag="Design", title="Video Direction and Mood Board",
             text=["Christine made the video and the mood board. The video is real places taxes pay for: parks, libraries, beaches, courts. The mood board is loud collage with cut-out photos everywhere."],
             pair=[("img/fee-video-direction.jpg", "Collage of parks, libraries, beaches and courts", "Video direction"), ("img/fee-moodboard.jpg", "Collage-style poster references", "Mood board")]),
        dict(when="Dec 3", title="Honorable Mention",
             text=['Christine and I got an honorable mention from SVSD for showing strong signals. Basically, they see us as prospects. <a href="https://svsdschool.github.io/competition/gallery/" target="_blank" rel="noopener">See the gallery &nearr;</a>']),
    ],
    evo=[("img/fee-v1-res.jpg", "Boxes", "Accurate, but it read like a spreadsheet."),
         ("img/fee-v2-res.jpg", "Floating", "Sized by spending, and way too busy."),
         ("img/fee-v3-res.jpg", "File Folders", "Nation, State and City, hand lettered."),
         ("img/fee-v4-res.jpg", "Out of $100", "Numbers you can actually picture.")],
    reflect=[("What worked", "Out of $100. That's when the numbers started making sense."),
             ("What I'd do differently", "The mood board called for real photo cutouts. We shipped with emoji stand-ins, and that's the first thing I'd fix."),
             ("What's next", 'We got an honorable mention for showing strong signals. <a href="https://svsdschool.github.io/competition/gallery/" target="_blank" rel="noopener">See the gallery</a>.')],
    next=("branch-out.html", "Branch Out"),
    foot="Data: U.S. Treasury, U.S. Census Bureau and state budget reports",
)

BRANCH = dict(
    slug="branch-out", name="Branch Out", when="Summer 2025 · Salesforce",
    desc="a swipe-based way for college students to find open source projects matched to their year, languages and interests.",
    sub="A college student who feels intimidated about contributing to open source needs to find a project that fits their level, but it's hard to find a good range of open source projects on GitHub.",
    meta=[("Role", "Front end and design lead"), ("Team", "Nathan, Jackie and me"), ("Program", "Futureforce Tech Launchpad")],
    links=[("Try it", "https://branchout.tech"), ("Code", "https://github.com/Team-10-FTL/branch-out")],
    nums=[("1 of 30", "picked from 3,000+ applicants", "Salesforce Futureforce Tech Launchpad, 2025"), ("3 of 3", "of us got return offers")],
    log=[
        dict(when="Jun 2025", tag="Research", title="Where Do You Even Start?",
             text=["Everyone tells students to contribute to open source. Then you search GitHub and it's hard to find a good range of projects to start with.",
                   "Our cohort was 30 students trying to get into tech, so we built for people like us."]),
        dict(when="Jul 2025", tag="Design", title="Three Questions",
             text=["Your year in school, your languages, what you're into. Every match after that comes from those three answers."],
             img=("img/bo-prefs.webp", "Preferences: year, languages and topics", "Three answers decide every match, so a first-year doesn't get handed a senior-level repo.")),
        dict(when="Jul 2025", tag="Design", title="One Repo at a Time",
             text=["Swipe right to save, left to skip. One card is a lot less scary than a page of results."],
             img=("img/bo-swipe.webp", "Swiping through repos one at a time", "One card at a time, because a page of results is what made this scary in the first place.")),
        dict(when="Jul 2025", tag="Tech", title="READMEs You Can Actually Read",
             text=["READMEs are written for the people who already work on the project. Gemini summarizes each one in plain language for someone seeing it for the first time."],
             img=("img/bo-summary.jpg", "A repo card with an AI summary", "Gemini rewrites each README for someone seeing the project for the first time.")),
        dict(when="Aug 2025", tag="Tech", title="Who Did What",
             text=["I led design and the front end, and did some of the MCP work. Nathan and Jackie owned the back end."],
             list=["Design across the app", "Swipe cards, preferences and search", "Keyboard shortcuts for swiping", "Mobile layouts and dark mode", "Some of the MCP work"],
             img=("img/bo-team.jpg", "Taliyah, Nathan and Jackie")),
        dict(when="Aug 2025", tag="Business", title="Demo Day",
             text=["Our pitch put Branch Out next to GitHub, Devpost and LeetCode. GitHub helps you find projects. Devpost feels made for students. LeetCode matches your skill level and teaches you. Branch Out does all of it in one place.",
                   "The product worked live, and all three of us got return offers."],
             img=("img/bo-demo.jpg", "Presenting at Salesforce: Branch Out next to GitHub, Devpost and LeetCode")),
    ],
    reflect=[("What worked", "The concept itself. It was also cool trying MCP when it was just getting started."),
             ("What I'd do differently", "Build a much bigger database, and create our own open source challenges by skill and topic. A little like LeetCode, but for contributing to real projects. I'd also use the newer AI tools that are out now.")],
    next=("in-hindsight.html", "In Hindsight"),
    foot="Built with Nathan Kenmognie and Jackie Jurado",
)

HIND = dict(
    slug="in-hindsight", name="In Hindsight", when="Oct 2026 to now",
    desc="Peep, an AI doomscrolling buddy that turns your TikTok saves into plans.",
    sub="A TikTok user who feels guilty about how long they scroll needs to get something out of what they save, but their saves disappear into folders they never open.",
    meta=[("Role", "Founder"), ("Platform", "Web, iOS next"), ("Stage", "MVP live")],
    links=[("Try it", "https://inhindsight.net"), ("Meet Peep", "https://inhindsight.net/peep")],
    nums=[("94%", "gave up finding a saved video", "Survey of 35 young adults, Nov 2026"), ("11", "waitlist signups in one day", "In Hindsight waitlist, Nov 2026")],
    log=[
        dict(when="Oct 2026", tag="Research", title="We Save Everything, Then Forget It All",
             text=["Recipes, places, career advice. We save all of it and almost never go back.",
                   "Over half the world is on social media, and the apps barely do anything with what you save. In my research doc I called it a lack of depth in social media archival formatting. Basically, your saves go nowhere.",
                   "Hence the name. You look back at what you already watched, in hindsight, and actually use it."],
             img=("img/ih-saves-graveyard.jpg", "Printed saved videos piled up", "Where most saves end up: kept, then never opened again.")),
        dict(when="Oct 2026", tag="Tech", title="Know Your Scroll",
             text=["First I built a dashboard. Upload your TikTok export and see your scroll as a timeline, your topics and your rhythm. Everything stays in your browser."],
             img=("img/ih-v1-dash.jpg", "The first In Hindsight dashboard", "The first version: upload your TikTok export and see your scroll as a timeline, topics and rhythm.")),
        dict(when="Nov 9", tag="Research", title="35 Surveys, 5 Interviews",
             text=["I posted a survey on SideChat, Snapchat, Reddit and iMessage and got 35 responses in a day. The surveys told me what people do. The interviews told me how scrolling feels.",
                   "The answers I kept rereading were people wanting something out of it:"],
             list=["“I wish I could turn my inspiration, recipes, outfits, and products into something tangible.”",
                   "“For my links to be organized automatically”",
                   "“Feeling like I remember or was impacted by what I watched”"],
             src="In Hindsight survey of 35 young adults, mostly USC students, shared on SideChat, Snapchat, Reddit and iMessage, Nov 9, 2026",
             nums=[("94%", "gave up finding a save"), ("69%", "scroll longer than they meant to"), ("66%", "have 200+ saves")]),
        dict(when="Nov 2026", tag="Design", title="You Saved It. Now Use It.",
             text=["So the product changed. Recipes go to Reminders, places go to Maps, plans go to Calendar."],
             img=("img/ih-v2-act.jpg", "The Act tab", "After the survey, saves started turning into lists, maps and plans in apps people already use.")),
        dict(when="Nov 2026", tag="Design", title="How It Flows",
             text=["The main things you can do on the live site, from landing to actually using what you saved."],
             img=("img/ih-user-flow.jpg", "User flow: land, bring your data, look back, rediscover, act, with Peep as a concept", "The flow on the live site today. Peep is the next piece, so it's marked as a concept.")),
        dict(when="Nov 2026", tag="Design", title="Peep",
             text=["Peep, as in “I peeped it.” Also, it's cute.",
                   "Before you scroll, Peep asks what you're on TikTok for. While you scroll, Peep gets sleepy. Find something good, share it to Peep, and it gets filed. Every Sunday your week gets recapped like a feed.",
                   "Peep is a concept right now. It's next on the list to build."],
             img=("img/ih-peep-screens.jpg", "Peep concept screens: what you're here for, a sleepy timer, share to Peep, a weekly recap, and keep or let it go", "Peep is a concept. These screens show how it would work, from asking what you're here for to the Sunday recap.")),
        dict(when="Nov 2026", tag="Business", title="Who Else Is Doing This",
             text=["Opal, one sec and Screen Time track your time. TikTok Collections, Dewey and TapFold hold your saves. None of them look at what you saved and do something with it. That's the gap."],
             img=("img/ih-competition.jpg", "Competitive map: time-focused versus content-focused, passive versus proactive", "Some apps track your time and some hold your saves. None do something with what you saved.")),
        dict(when="Nov 2026", tag="Business", title="How High Is Up?",
             text=["19.4 million U.S. college students to start, then 100 million U.S. adults on TikTok. Free to use, Plus at $4 a month. 63% of people I surveyed said yes or maybe to paying, and 11 joined the waitlist in one day."],
             src="DataReportal 2026; Pew Research Center 2025; U.S. Census Bureau 2025; National Student Clearinghouse, Fall 2025; In Hindsight survey of 35 young adults, mostly USC students, shared on SideChat, Snapchat, Reddit and iMessage, Nov 9, 2026",
             img=("img/ih-business.jpg", "Free, Plus at $4 a month, and sharing", "Free to start, with Plus at $4 a month. 63% of people I surveyed said yes or maybe to paying.")),
        dict(when="2027", tag="Business", title="Where It's Going",
             text=["The MVP is live and took 2 months. Next is a private beta for 100 people in January, Peep on iOS in the spring, and 1,000 users by summer. I applied for a $3,000 IYA Ignite grant to get to the beta."],
             img=("img/ih-milestones.jpg", "Milestones from MVP to 1,000 users", "From the live MVP to a 100-person beta in January and 1,000 users by summer.")),
    ],
    evo=[("img/ih-v1-dash.jpg", "Dashboard", "Oct 2026: see your scroll as a timeline, topics and rhythm."),
         ("img/ih-v2-act.jpg", "Saves to Action", "After the survey: saves become lists, maps and plans."),
         ("img/ih-v3-peep.jpg", "Peep", "Nov 2026: the site leads with Peep and the beta waitlist.")],
    reflect=[("What worked", "Finding something niche. Not much out there targets this problem, and once In Hindsight is fully built, it does it best."),
             ("What I'd do differently", "I built the dashboard first and asked people second. It worked out, but I'd flip it."),
             ("What's next", "Get a grant, publish In Hindsight to the public as an app or browser extension, and stay on the timeline: a 100-person beta in January, Peep on iOS in the spring, and 1,000 users by summer.")],
    next=("bite-back.html", "Bite Back"),
    foot="Not affiliated with TikTok",
)

BITE = dict(
    slug="bite-back", name="Bite Back", when="Fall 2026 to now · IYA Garage Experience",
    desc="chef-led small plates dinners made from invasive species, with the story behind every bite.",
    sub="An adventurous eater who feels unsure about eating invasive species needs to taste them and hear why they matter, but they almost never show up on a menu.",
    meta=[("Role", "Product"), ("Team", '<a href="https://www.linkedin.com/in/maya-parthasarathy/" target="_blank" rel="noopener">Maya Parthasarathy</a>, <a href="https://www.linkedin.com/in/jones-mays-ii-21a2a6215/" target="_blank" rel="noopener">Jones Mays</a>, <a href="https://www.linkedin.com/in/maxine-ivey-624070268/" target="_blank" rel="noopener">Maxine Ivey</a> and me'), ("Program", "IYA Garage Experience (GX)"), ("Stage", "First dinner in December")],
    links=[("Instagram", "https://www.instagram.com/biteback.la/"), ("About GX", "https://iovine-young.usc.edu/careers-learning-outcomes#capstone-experience-fusing-innovation-and-industry")],
    nums=[("30+", "guests at a teammate's 3 dinners", "Used as research for Bite Back, 2026"), ("$40", "a seat at Dinner #1")],
    log=[
        dict(when="Fall 2026", tag="Business", title="What GX Is",
             text=["GX is the Garage Experience, the Iovine and Young Academy's senior capstone. It's a student-led research and development project that runs two semesters, with mentorship from faculty and people in industry. You pick the problem, and you have the whole year to build toward it."]),
        dict(when="Fall 2026", tag="Product", title="Invasiv",
             text=["It started as Invasiv, a food product made from invasive species. Then we tried invasive food consulting. Then back to products: a brand making different things from invasive species."]),
        dict(when="Fall 2026", tag="Research", title="Nobody's Eating Them",
             text=["Lots of invasive species are edible. People just don't know they're available, what they taste like, or that eating them helps. It's exposure, and it's what we think belongs in our diets."],
             nums=[("$21B", "a year: what invasive species cost the U.S."), ("6\u20137", "exposures before people start liking a new food")],
             src="Fantle-Lepczyk et al., Science of the Total Environment (2022); chef Bun Lai via CBC"),
        dict(when="Oct 2026", tag="Design", title="Pull Up a Chair",
             text=["So it became a dinner. Chef-led small plates made from edible invasive species, with the story behind each one. Familiar formats make a new ingredient easier to try.",
                   "It's for adventurous eaters, 21 to 35, who care about the environment and like a curated night out."],
             list=["Discover: see the menu and the concept", "Book: reserve a seat and share dietary needs", "Arrive and eat: small plates, a story with each", "Take away: recipes and where to find the ingredients locally", "Follow up: a short survey"],
             img=("img/bb-brand.jpg", "Brand direction from our deck: Pull up a chair. Eat the invasion.", "A dinner is a familiar format, which makes a new ingredient easier to try.")),
        dict(when="Oct 2026", tag="Design", title="Mood Board",
             text=["Supper clubs, handwritten menus, ingredients labeled right on the plate, long tables with candles. Warm, a little playful, and close enough to touch."],
             img=("img/bb-moodboard.jpg", "Our prototype mood board", "Supper clubs, handwritten menus and labels on the plate: warm, a little playful, close enough to touch.")),
        dict(when="Oct 2026", tag="Research", title="Why Animals",
             text=["We focus on invasive animals over plants. They're easier to source. For plants, our only real option was basically trespassing."]),
        dict(when="Oct 2026", tag="Research", title="Three Dinners to Learn From",
             text=["One of our teammates hosted three dinners for a personal project, and we're using them as research for Bite Back. 30+ people came and the dinners made $300. We also got 10 email signups and 12 QR scans on campus."],
             img=("img/bb-dinners.jpg", "Three previous dinners: 30+ people, $300", "A teammate's three dinners, which we're using as research: 30+ people and $300.")),
        dict(when="Nov 2026", tag="Design", title="Four Courses",
             text=["Every dish is built around an invasive species."],
             list=["Green crab bisque, with seasonal salad and warm bread", "Catfish nuggets", "Asian carp hush puppies", "Ice plant ice cream"],
             img=("img/bb-menu.jpg", "The four course menu", "Every course is built around an invasive species.")),
        dict(when="Nov 2026", tag="Business", title="Does It Make Money?",
             text=["Dinner #1 is 10 paying guests at $40. That's $400 in, $364 in costs, and $36 left over. Small, but it breaks even, which is the goal.",
                   "Bigger picture: about $11M a year in LA adults 20 to 34 who'd book a dinner like this, and about $43K we could realistically capture by year two."],
             src="Market Intelo Supper Club Market Report (2025); U.S. Census ACS, Los Angeles County; Bite Back estimates",
             img=("img/bb-model.jpg", "Dinner #1 financial model", "10 guests at $40 breaks even with $36 left over, which is the goal for Dinner #1.")),
        dict(when="Nov 2026", tag="Business", title="Who Else Is Doing This",
             text=["There are one-night invasive dinners in Vancouver and Kaua\u02bbi, invasive restaurants in Connecticut and London, and supper clubs all over LA. Nobody is doing recurring invasive species dinners in LA at $40 a seat."]),
        dict(when="Nov 2026", tag="Business", title="Every Dinner Becomes Content",
             text=["10 people at the table, thousands watching online. We host, film, post, grow, then scale. Our socials are set up at @biteback.la and we're drafting posts now. The goal is 50K followers by May 2027."]),
        dict(when="Dec 2026", tag="Product", title="Dinner #1",
             text=["A 10-person dinner for IYA's C10 cohort. We want to see who shows up, what they'll pay, and whether it breaks even."],
             img=("img/bb-dinner1.jpg", "Dinner #1 concept")),
    ],
    reflect=[("What worked", "Finding something niche. Eating invasive species is a modern take on environmental activism."),
             ("What I'd do differently", "I was into an animal product we could get into Erewhon, and I still think it could happen. We went with dinners because they were the most doable within the school year."),
             ("What's next", "Getting noticed among everything else in your feed. We're submitting a grant application, posting before our first small plates dinner in December, and aiming for 10K followers over winter break off that first dinner's content. We're also looking at pairing the invasive species with ingredients that are actually good for you, so eating it helps you as well as the planet. Stay tuned on <a href=\"https://www.instagram.com/biteback.la/\" target=\"_blank\" rel=\"noopener\">our Instagram</a>.")],
    next=("karls-friend-bart.html", "Karl's Friend Bart"),
    foot="An IYA Garage Experience project",
)

HANG = dict(
    slug="the-hangout", name="The Hangout", when="Spring 2026 · IDSN-522, Inclusive Design and Design Allyship",
    desc="an inclusive design toolkit for low-pressure third spaces where tween girls can connect, create and just be.",
    sub="A tween girl who feels pressure about how she looks online needs to find a low-pressure place to figure out who she is, but third spaces have disappeared and social media fills the gap.",
    meta=[("Team", "Natalie Guldalian, Sierra McRay, Bradli Powell, Maia Weingard and me"), ("Class", "IDSN-522 with Professor Wolter"), ("Deliverable", "Inclusive design toolkit")],
    links=[],
    back="/#classwork", backlabel="All class projects", nextlabel="Next class project",
    book=dict(title="The Toolkit", hint="Our final group deliverable. Click a page edge, swipe, or use your arrow keys to flip through.",
              pages=[f"img/hangout/p{n:02d}.jpg" for n in range(1, 21)]),
    log=[
        dict(when="Start", tag="Research", title="Where It Started",
             text=["I came in curious about third spaces, and how few of them are left now that so much of life has moved online. One teammate cared about mental health. Another wanted to focus on teen girls. Put together, that was our niche: third spaces where teen girls can actually thrive."]),
        dict(when="Research", tag="Research", title="The In-Between Is Collapsing",
             text=["\u201cTween\u201d started in the 1980s as a marketing term. Now the stage itself is shrinking. Girls 10 to 13 have adult beauty routines, and in 2023 tweens 8 to 12 drove 49% of U.S. skincare sales growth."],
             src="Figures as cited in our toolkit"),
        dict(when="Research", tag="Research", title="Third Spaces",
             text=["Third spaces are Ray Oldenburg's term for places outside home and school: parks, libraries, diners. Most of them are gone or cost money. When there's nowhere to go, identity gets built online, out of whatever the algorithm surfaces."]),
        dict(when="Solution", tag="Design", title="The Hangout",
             text=["Free pop-ups in libraries, parks and community centers, built around four kinds of activities: creative expression, social connection, physical play and STEAM. Brands can bring materials or expertise, but nothing gets sold."],
             list=["No likes, followers or public metrics", "Drop in, drop out, nothing graded", "Walk-ins always welcome, so no phone is required"]),
        dict(when="Solution", tag="Product", title="A Companion App",
             text=["The app tracks events, badges and photo booth pictures. There's no messaging. Parents approve every event and get a pickup code at check-in."]),
        dict(when="My part", tag="Design", title="What I Made",
             text=["I helped design the toolkit itself, and made the cover, Goals, Third Spaces and Design Guidelines pages."],
             pair=[("img/hangout/p07.jpg", "Third Spaces page", "Third Spaces"), ("img/hangout/p14.jpg", "Design Guidelines page", "Design Guidelines")]),
        dict(when="Guidelines", tag="Design", title="Design Guidelines",
             text=["Six inclusive design principles for anyone building a space like this:"],
             list=["Recognize exclusion", "Design for a range of needs", "Provide flexibility and choice", "Reduce physical and social barriers", "Prioritize clarity and simplicity", "Support independence and belonging"]),
    ],
    reflect=[("What worked", "The idea. I showed it to my tween cousin, who said it was great and that she'd want to share it with her friends or join in. Her friends liked it too.")],
    next=("eruca.html", "Eruca"),
    foot="IDSN-522 · Professor Wolter",
)

ERUCA = dict(
    slug="eruca", name="Eruca", when="Fall 2024 · ACAD-324, Practice of Design",
    desc="a carry-on with caterpillar-inspired wheels for cobblestones, transit and old stairs.",
    sub="A young traveler who feels frustrated about dragging a suitcase through European cities needs to roll over cobblestones and stairs easily, but standard suitcase wheels get stuck and break.",
    meta=[("Role", "Product management"), ("Team", "Altamush Merchant, Lauren Budovsky, Cayetana Moncayo, Henry Yin and me"), ("Class", "ACAD-324 with Professor Wolter")],
    links=[],
    back="/#classwork", backlabel="All class projects", nextlabel="Next class project",
    log=[
        dict(when="Analysis", tag="Research", title="Built for Airports",
             text=["The brief was biomimicry x luggage. Suitcases work fine in an airport. Then you hit cobblestone streets, public transit and stairs in historic buildings, and the wheels give out.",
                   "How might we redesign luggage for travelers 18 to 35 so it actually works in European cities, beyond the airport?"],
             img=("img/eruca/problem.jpg", "Travelers dragging suitcases over cobblestones")),
        dict(when="Definition", tag="Research", title="Rachel",
             text=["We surveyed and interviewed travelers, then built a persona: Rachel Chen, a 28-year-old UI/UX designer and digital nomad. Carry-on only, hard-shell, efficiency-obsessed, and loyal to her suitcase brand even though it lets her down on the road."]),
        dict(when="Ideation", tag="Design", title="Wheels, Carrying, Structure",
             text=["We grouped our brainstorm into wheels, carrying and structure, pinned two standouts from each, and put all six on an impact and feasibility matrix. Filtering by our How Might We first meant nothing landed in the reject corner."],
             img=("img/eruca/matrix.jpg", "Impact and feasibility matrix")),
        dict(when="Selection", tag="Design", title="Move Like a Caterpillar",
             text=["Millipedes, centipedes and caterpillars move in a wave, with each leg handling its own bump. So instead of 2 wheels per side, we designed a train of 6 to 8 small wheels, each with its own suspension. Tank treads were the other reference."],
             img=("img/eruca/inspiration.jpg", "Caterpillar movement study and tank tread reference")),
        dict(when="Branding", tag="Business", title="Eruca",
             text=["Eruca is Latin for caterpillar. The brand pairs Art Nouveau curves with earthy colors and metal accents, so it reads European and a little luxury."],
             img=("img/eruca/moodboard.jpg", "Art Nouveau mood board")),
        dict(when="Implementation", tag="Tech", title="Renders and CAD",
             text=["Sketches became renders, then CAD models of the wheel and rail system."],
             pair=[("img/eruca/renders.jpg", "Suitcase renders with wheel trains", "Renders, made with Vizcom"), ("img/eruca/cad.jpg", "CAD models of wheels and rails", "CAD")]),
        dict(when="Evaluation", tag="Research", title="Testing It on Real Ground",
             text=["We ran usability tests with people in our target age range and scenario tests on different surfaces. Rolling it felt natural. But people wanted 360-degree spin like the suitcases they already own, and to roll it tilted."],
             pair=[("img/eruca/lofi.jpg", "Lo-fi wheel prototype", "Lo-fi prototype"), ("img/eruca/testing.jpg", "Scenario testing on cobblestone and fabric", "Scenario testing")]),
        dict(when="Implementation", tag="Product", title="Rebuild",
             text=["Testing left us with three problems: the mechanism, direction and feasibility. So we ripped the wheels out of a real suitcase, 3D printed new wheels and rails, assembled, cut the rails shorter, reprinted, and spray painted it."],
             img=("img/eruca/finishing.jpg", "Final build: spray painting and assembly")),
        dict(when="Final", tag="Product", title="The Eruca Pod",
             text=["A luxury carry-on with arthropod wheels. If it went to production: a polycarbonate shell, sealed cork wheels for shock absorption, and a polyurethane coating."],
             img=("img/eruca/final.jpg", "The Eruca Pod")),
    ],
    reflect=[("What worked", "Borrowing from nature. Every final project had to use something from the natural world, and moving like a caterpillar was a cool way to do it."),
             ("What I'd do differently", "Look for more use cases earlier, from different perspectives around the globe. A product that works doesn't cover every case (ours didn't plan for wobbly stones), and finding the ones you missed is one way to innovate."),
             ("What's next", "Keep bringing nature into future products. It's right there, and it works beautifully.")],
    next=("alcove.html", "Alcove"),
    foot="ACAD-324 · Professor Wolter",
)

TABLE = dict(
    slug="alcove", name="Alcove", when="Spring 2026 · ACAD-445, Designing Products for Licensing",
    desc="a nesting coffee table for small first apartments: the smaller table slides out to expand the surface.",
    sub="A young adult who feels stuck about furnishing a first apartment needs to find one piece that works for work, living and hosting, but most furniture is cheap, bulky or single-use.",
    meta=[("Team", "Bodie Currier, Maya Parthasarathy, David Rodin, Jones Mays II and me"), ("Class", "ACAD-445, Designing Products for Licensing"), ("Built", "1/4 scale prototype")],
    links=[],
    back="/#classwork", backlabel="All class projects", nextlabel="Back to",
    nums=[("1/4", "scale prototype we built"), ("1 motion", "to expand the surface")],
    log=[
        dict(when="Purpose", tag="Research", title="Furniture That Grows With You",
             text=["Young adults furnishing their first apartment need furniture that's affordable and works for work, living and hosting, without taking over a small space. Most options make you pick: cheap but temporary, stylish but single-purpose, or functional but huge.",
                   "Our idea: furniture that works by day, lives by night, and hosts friends without crowding the room."]),
        dict(when="Research", tag="Research", title="Julie and Alex",
             text=["We built two personas from our interviews."],
             list=["<b>Julie</b>, a UX designer in a 500 sq ft downtown studio. Curated, warm neutrals, hosts small dinners. Hates visually heavy furniture and pieces that look too convertible.",
                   "<b>Alex</b>, a junior marketing associate with a roommate, working from home 3 to 4 days a week. Wants something that feels adult and affordable. Hates bulky, wobbly lift-top tables."]),
        dict(when="Research", tag="Research", title="The Gap",
             text=["We mapped what's out there twice: simple versus complex, and compact versus space-consuming. The corner we wanted, simple, multi-functional and compact, was basically empty."],
             pair=[("img/table/map1.jpg", "Competitor map: intuitive versus complex, single-purpose versus multi-functional", "Simple and multi-functional"), ("img/table/map2.jpg", "Competitor map: modern versus over-complicated, space-consuming versus compact", "Modern and compact")]),
        dict(when="Definition", tag="Design", title="How Might We",
             text=["How might we design a coffee table that intuitively transforms between experiences without overwhelming a small apartment?"],
             list=["Simple: one motion, no tools, stable for years", "Multi-functional: coffee table, work surface and dining", "Space-efficient: small when closed, never doubles its visual footprint", "Aesthetically pleasing: clean, neutral, premium"]),
        dict(when="Ideation", tag="Design", title="My Sketches",
             text=["Two of my concepts: a charcuterie tray with removable ceramic dishes that fit together like puzzle pieces, basically adult Lunchables, and Jenga seats, small cushions that stack into one corner piece and make cleaning up kind of fun."],
             img=("img/table/sketch-concepts.jpg", "My sketches for a charcuterie tray and Jenga seats")),
        dict(when="Ideation", tag="Design", title="Other Directions",
             text=["The team explored a rising top that separates private and social space, a game table with ottomans tucked underneath, and a boxy walnut nesting set with a glass top and an ottoman."],
             pair=[("img/table/gametable.jpg", "Game table with ottomans tucked underneath", "Game table"), ("img/table/render.jpg", "Walnut nesting set with glass top and ottoman", "Walnut nesting set")]),
        dict(when="Development", tag="Design", title="Waterfall Edges",
             text=["We landed on three nesting tables with soft waterfall edges. The smaller tables slide out from under the largest one to expand the surface. No hardware, no moving parts."],
             pair=[("img/table/waterfall.jpg", "Light wood nesting tables with waterfall edges", "Direction"), ("img/table/cad2.jpg", "CAD models of the nesting pieces", "CAD")]),
        dict(when="Development", tag="Tech", title="Making It",
             text=["We 3D printed molds, bent and glued the wood layers, clamped them, and sanded and stained the finished pieces."],
             img=("img/table/print.jpg", "3D printing the molds")),
        dict(when="Development", tag="Product", title="In the Shop",
             pair=[("img/table/build2.jpg", "Gluing and pressing the wood layers", "Pressing"), ("img/table/build3.jpg", "Clamping the bent pieces", "Clamping")]),
        dict(when="Final", tag="Product", title="Final Prototype",
             text=["Built at 1/4 scale. The smaller table slides out from beneath the larger one to instantly expand the surface: compact, intuitive and clean."],
             pair=[("img/table/assembled.jpg", "Raw assembled nesting tables", "Before finishing"), ("img/table/proto.jpg", "Finished stained prototype, closed and open", "Finished")]),
        dict(when="Final", tag="Product", title="Alcove at Home",
             img=("img/table/renders2.jpg", "Renderings of Alcove in a living room")),
    ],
    reflect=[("What worked", "Keeping it simple. I was skeptical because it was so basic, but when a product is straight to the point, it ends up with a lot of use cases."),
             ("What I'd do differently", "Adjust a few minor details. For the extreme modern look we were going for, the 1/4 scale prototype came out pretty good overall.")],
    next=("/#work", "Selected Work"),
    foot="ACAD-445 · Designing Products for Licensing",
)

UPDO_HERO = """    <figure class="updo-hero" aria-label="Playable demo of the Updo Clip: the Blynk app, the bag charm and the clip">
      <style>
        .updo-hero{position:relative;margin:32px 0 0;border-radius:20px;overflow:hidden;padding:22px 20px 18px;
          background:radial-gradient(120% 90% at 35% 30%,#fff 0%,#fde3ee 48%,#dcefe2 100%);font-family:Inter,system-ui,sans-serif}
        .updo-hero .uh-row{display:grid;gap:16px;align-items:center}
        .updo-hero .uh-r1{grid-template-columns:minmax(0,1.55fr) minmax(0,1fr)}
        .updo-hero .uh-r2{grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);margin-top:14px;align-items:end}
        .updo-hero .uh-stage{perspective:900px}
        .updo-hero .uh-bow{position:relative;transform-origin:50% 70%;will-change:transform}
        .updo-hero .uh-bow img{display:block;width:100%;height:auto;filter:drop-shadow(0 22px 24px rgba(90,40,60,.22))}
        .updo-hero canvas.uh-mini{position:absolute;left:39.62%;top:21.75%;width:19.85%;height:34.95%;image-rendering:pixelated}
        .updo-hero .uh-screen{background:#111;border-radius:24px;padding:11px;box-shadow:0 18px 30px rgba(0,0,0,.18),inset 0 0 0 2px #2a2a2a}
        .updo-hero canvas.uh-big{display:block;width:100%;height:auto;aspect-ratio:240/280;border-radius:14px;image-rendering:pixelated;background:#000}
        .updo-hero .uh-lab{display:block;margin:9px 0 0;text-align:center;font:600 11px/1 ui-monospace,Menlo,monospace;letter-spacing:.08em;text-transform:uppercase;color:#7a6a70}
        .updo-hero .uh-res{position:absolute;left:20px;top:18px;font:800 13px/1 Inter,system-ui,sans-serif;padding:9px 14px;border-radius:999px;color:#fff;opacity:0;transform:translateY(-6px);transition:opacity .15s,transform .15s}
        .updo-hero .uh-res.on{opacity:1;transform:none}.updo-hero .uh-res.c{background:#00c85a}.updo-hero .uh-res.p{background:#ff3b3b}
        .updo-hero .uh-game{margin:16px 0 0;background:rgba(255,255,255,.8);border-radius:16px;padding:14px 16px;box-shadow:0 6px 18px rgba(60,30,40,.08)}
        .updo-hero .uh-clue{margin:0;font-size:15px;line-height:1.45;color:#2a2226}.updo-hero .uh-clue span{display:block;font:700 10px/1 ui-monospace,Menlo,monospace;letter-spacing:.1em;text-transform:uppercase;color:#a07a8a;margin-bottom:6px}
        .updo-hero .uh-form{display:flex;gap:8px;margin:12px 0 0}.updo-hero .uh-form[hidden]{display:none}
        .updo-hero{color-scheme:light;color:#2a2226}
        .updo-hero .uh-form input{flex:1;min-width:0;font:500 16px Inter,system-ui,sans-serif;padding:10px 12px;border-radius:10px;border:1.5px solid #e6d2da;background:#fff;color:#2a2226;-webkit-text-fill-color:#2a2226;caret-color:#ff69b4;outline:none}
        .updo-hero .uh-form input::placeholder{color:#a8949c;-webkit-text-fill-color:#a8949c;opacity:1}
        .updo-hero .uh-form input:focus{border-color:#ff69b4}
        .updo-hero .uh-form button{font:700 14px Inter,system-ui,sans-serif;border:0;border-radius:10px;padding:0 14px;cursor:pointer}
        .updo-hero .uh-go{background:#00c85a;color:#fff}.updo-hero .uh-pass{background:#ff3b3b;color:#fff}
        .updo-hero .uh-msg{display:block;min-height:1.2em;margin-top:6px;font-size:13px;color:#b0405e}
        .updo-hero .uh-form.shake{animation:uhshake .3s}@keyframes uhshake{25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
        .updo-hero .uh-cover{position:absolute;inset:11px;border-radius:14px;display:grid;place-items:center;text-align:center;background:#000;color:#ff69b4;
          font:600 12px/1.4 ui-monospace,Menlo,monospace;opacity:0;transition:opacity .15s;pointer-events:none;padding:10px;overflow:hidden}
        .updo-hero .uh-cover b{display:block;font-size:clamp(12px,3.2vw,16px)}.updo-hero .uh-cover small{display:block;margin-top:6px;font-size:10px;color:#c98aa8}
        .updo-hero .uh-screen{position:relative}
        .updo-hero .uh-foot{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:6px}.updo-hero .uh-foot .uh-msg{margin:0}
        .updo-hero .uh-mute{flex:none;font:600 11px Inter,system-ui,sans-serif;border:1px solid #ecdbe2;border-radius:999px;padding:5px 10px;background:#fff;color:#7a6a70;cursor:pointer}
        .updo-hero button.bl-btn,.updo-hero button.bl-sel,.updo-hero button.bl-wheel,.updo-hero button.ch-btn,.updo-hero .bl-menu button{font:inherit;color:inherit;cursor:pointer}
        .updo-hero button.bl-sel{width:100%;border:0;text-align:left}.updo-hero button.bl-btn{background:#fff}.updo-hero button.bl-btn.on{background:#23c48e}
        .updo-hero button.bl-wheel{border:0;padding:0}.updo-hero button.ch-btn{background:transparent;padding:0}
        .updo-hero .bl-menu[hidden]{display:none}.updo-hero .bl-menu button{display:block;width:100%;text-align:left;border:0;background:none;padding:3px 8px;font-size:10px}
        .updo-hero .bl-menu button.hi{background:#eef0ff;color:#3b2bd0;font-weight:700}.updo-hero .bl-menu button:hover{background:#f4f4f8}
        .updo-hero .ch-btn{border-color:rgba(106,63,208,.5)!important;animation:uhpulse 2s infinite}@keyframes uhpulse{50%{box-shadow:0 0 0 6px rgba(106,63,208,.15)}}
        /* Blynk mockup */
        .updo-hero .bl{position:relative;z-index:2;background:#fff;border-radius:22px;padding:12px 12px 14px;box-shadow:0 14px 28px rgba(60,30,40,.14),inset 0 0 0 1px #eee;font-size:11px;color:#222}
        .updo-hero .bl-top{display:flex;justify-content:space-between;align-items:center;color:#999;font-size:10px}
        .updo-hero .bl-title{font-weight:700;font-size:14px;margin:6px 0 10px}
        .updo-hero .bl-grid{display:grid;grid-template-columns:auto 1fr;gap:10px 12px;align-items:start}
        .updo-hero .bl-k{font-size:9px;color:#888;margin-bottom:4px}
        .updo-hero .bl-btn{width:52px;height:52px;border-radius:50%;border:1.5px solid #333;display:grid;place-items:center;font-weight:700;font-size:10px;transition:background .15s,color .15s,border-color .15s}
        .updo-hero .bl-btn.on{background:#23c48e;border-color:#23c48e;color:#fff}
        .updo-hero .bl-selw{position:relative}
        .updo-hero .bl-sel{display:flex;justify-content:space-between;background:#f2f2f4;border-radius:6px;padding:6px 8px;font-size:11px}
        .updo-hero .bl-sel i{font-style:normal;color:#6a3fd0}
        .updo-hero .bl-menu{position:absolute;left:0;right:0;top:100%;margin-top:3px;background:#fff;border-radius:8px;box-shadow:0 8px 20px rgba(0,0,0,.18);padding:4px 0;z-index:3}
        .updo-hero .bl-menu div{padding:3px 8px;font-size:10px}.updo-hero .bl-menu div.hi{background:#eef0ff;color:#3b2bd0;font-weight:700}
        .updo-hero .bl-color{grid-column:1/-1;display:flex;align-items:center;gap:12px}
        .updo-hero .bl-wheel{position:relative;width:62px;height:62px;border-radius:50%;flex:none;
          background:radial-gradient(circle,#fff 0,rgba(255,255,255,0) 68%),conic-gradient(red,#ff0,lime,cyan,blue,#f0f,red)}
        .updo-hero .bl-pick{position:absolute;width:12px;height:12px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #333;transform:translate(-50%,-50%);transition:left .3s,top .3s}
        .updo-hero .bl-swatch{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:middle;margin-right:6px}
        .updo-hero .bl-rgb{font:600 10px ui-monospace,Menlo,monospace;color:#555;white-space:nowrap}
        .updo-hero .bl-vals{grid-column:1/-1;display:flex;gap:10px}
        .updo-hero .bl-vals div{flex:1;background:#f6f6f8;border-radius:8px;padding:6px 8px}
        .updo-hero .bl-vals b{display:block;font-size:16px}
        .updo-hero .bl-tap{position:absolute;width:34px;height:34px;border-radius:50%;background:rgba(106,63,208,.35);border:2px solid rgba(106,63,208,.9);opacity:0;pointer-events:none;z-index:4}
        /* bag charm */
        .updo-hero .ch{position:relative}
        .updo-hero .ch img{display:block;width:100%;height:auto;filter:drop-shadow(0 16px 18px rgba(90,40,60,.2))}
        .updo-hero .ch-led{pointer-events:none;position:absolute;left:37.2%;top:51%;width:14px;height:16px;margin:-8px 0 0 -7px;border-radius:50%;opacity:0;transition:opacity .06s}
        .updo-hero .ch-btn{position:absolute;left:50%;top:57.9%;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;border:3px solid rgba(80,60,200,.0);transition:border-color .1s,transform .1s}
        .updo-hero .ch-btn.press{border-color:rgba(80,60,200,.75);transform:scale(.85)}
        .updo-hero .ch-note{pointer-events:none;position:absolute;left:47%;top:38%;font-size:22px;color:#6a3fd0;opacity:0;transition:opacity .08s}
        @media(max-width:520px){.updo-hero{padding:16px 12px 14px}.updo-hero .uh-r2{grid-template-columns:minmax(0,1fr) minmax(0,.9fr)}.updo-hero .bl{padding:10px}.updo-hero .bl-wheel{width:48px;height:48px}.updo-hero .bl-btn{width:42px;height:42px}}
        .evo-row{grid-template-columns:repeat(3,minmax(0,1fr))}.evo-row img{aspect-ratio:3/4;object-fit:contain;object-position:center;background:#fff}
        @media(max-width:520px){.evo-row{grid-template-columns:minmax(0,1fr)}}
      </style>
      <div class="uh-row uh-r1">
        <div class="uh-stage"><div class="uh-bow"><img src="img/updo/bow-cut.webp" alt="The Updo Clip, a pink and green fabric bow with a screen in the middle"><canvas class="uh-mini" width="240" height="280" aria-hidden="true"></canvas></div></div>
        <div><div class="uh-screen"><canvas class="uh-big" width="240" height="280" aria-hidden="true"></canvas><div class="uh-cover"><span><b>On your head</b><small>Only your friends can see it</small></span></div></div><span class="uh-lab">On the Clip</span></div>
      </div>
      <div class="uh-row uh-r2">
        <div><div class="bl">
          <div class="bl-top"><span>&lsaquo;</span><span>&#9679; &#9679; &#9679;</span></div>
          <div class="bl-title">Updo Clips</div>
          <div class="bl-grid">
            <div><div class="bl-k">Start Round</div><button type="button" class="bl-btn" aria-label="Start or stop a round">OFF</button></div>
            <div class="bl-selw"><div class="bl-k">Game Deck</div><button type="button" class="bl-sel" aria-label="Choose a deck"><b>Food</b><i>&#9662;</i></button>
              <div class="bl-menu" hidden><button type="button" class="hi">Food</button><button type="button">Slang</button><button type="button">Brands</button><button type="button">Memes</button><button type="button">Emotions</button><button type="button">Christmas</button><button type="button">Celebrities</button></div></div>
            <div class="bl-color"><button type="button" class="bl-wheel" aria-label="Pick a flash color"><span class="bl-pick" style="left:88%;top:30%"></span></button><div><div class="bl-k">Set Flash Color</div><span class="bl-swatch"></span><span class="bl-rgb">255 0 255</span></div></div>
            <div class="bl-vals"><div><span class="bl-k">Score</span><b class="bl-score">0</b></div><div><span class="bl-k">Passes</span><b class="bl-pass">0</b></div></div>
          </div>
        </div><span class="uh-lab">Blynk App</span></div>
        <div><div class="ch"><img src="img/updo/charm-cut.webp" alt="The bag charm: a Photon 2 on a breadboard in a pink pouch"><span class="ch-led"></span><button type="button" class="ch-btn" aria-label="Bag charm button: start or stop a round"></button><span class="ch-note" aria-hidden="true">&#9834;</span></div><span class="uh-lab">Bag Charm</span></div>
      </div>
      <span class="uh-res" aria-hidden="true"></span>
      <div class="uh-game">
        <p class="uh-clue" aria-live="polite">Try it: pick a deck and a flash color in the app, then press <b>Start Round</b> or the charm's button.</p>
        <form class="uh-form" hidden><input type="text" placeholder="Type your guess" autocomplete="off" aria-label="Your guess"><button type="submit" class="uh-go">Guess</button><button type="button" class="uh-pass">Pass</button></form>
        <div class="uh-foot"><span class="uh-msg" aria-live="polite"></span><button type="button" class="uh-mute" aria-pressed="true">Sound On</button></div>
      </div>
    </figure>
    <p class="video-cap">Play a round. Everything works like my code: the app and the charm's button both start and stop it, the deck and flash color sync to the clip and charm, and every guess leans the clip, flashes the LED and updates the score.</p>
    <script src="updo-hero.js?v=__UPDOV__" defer></script>
"""
import hashlib as _h
UPDO_HERO = UPDO_HERO.replace("__UPDOV__", _h.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "updo-hero.js"), "rb").read()).hexdigest()[:8])

UPDO = dict(
    slug="updo-clip", name="Updo Clip", when="Fall 2026 · TAC-348, Making Smart Devices",
    desc="a hair clip with a screen that plays Heads Up, run by a Photon 2 bag charm, Blynk and Losant.",
    sub="A girl into fashion and tech who feels limited about what her accessories can do needs to wear something cute that's also interactive, but most smart wearables are built to look like gadgets.",
    meta=[("Role", "Solo project"), ("Class", "TAC-348, Making Smart Devices"), ("Built With", "ESP32-S3 display, Particle Photon 2, Blynk, Losant")],
    links=[],
    hero=UPDO_HERO,
    back="/#classwork", backlabel="All class projects", nextlabel="Next class project",
    video=("aE44A0iOqL0", "Sizzle reel."),
    log=[
        dict(when="Nov 2026", tag="Design", title="Hair Clips With Screens",
             text=["My first idea was headphones that show the album cover of whatever's playing. I switched to a set of 2 hair clips with decently large screens, for people into fashion and tech who want a new way to express themselves."]),
        dict(when="Design Review", tag="Design", title="Make It a Game",
             text=["After my TA design review, I narrowed it down to one thing: Heads Up. The clip shows a word, your friends act it out, and you lean your head to the side to answer. One side is correct, the other is pass. Idle mode and fashion add-ons would come later if I had time."]),
        dict(when="Breadboard", tag="Tech", title="The Bag Charm",
             text=["A Particle Photon 2 runs the game. It has a start button, an RGB LED that flashes green for correct and red for pass, and a buzzer for the 3-beep countdown, the beeps and the end tune. It picks the words and keeps the 60 second timer and the score."],
             img=("img/updo/wiring.jpg", "Fritzing wiring diagram of the bag charm and clip", "Wiring")),
        dict(when="The Clip", tag="Tech", title="Tilt to Answer",
             text=["The clip is an ESP32-S3 board with a 1.69\" screen and a built-in IMU, on a 3.7V 400mAh LiPo. It shows the word and reads the tilt. A tilt threshold of 0.25 was too sensitive, so I landed on 0.4, with 2 seconds between answers."],
             pair=[("img/updo/clip-test.jpg", "Holding the clip board next to the breadboard", "First words on the screen"), ("img/updo/battery.jpg", "Back of the clip board with the battery", "Running on battery")]),
        dict(when="Cloud", tag="Tech", title="Getting Them Talking",
             text=["The two boards don't talk directly. Losant sits in the middle: the Photon sends each word and the clip sends back correct or pass. Both run off my phone's hotspot. Most of my time went here. Fixes that finally worked: no apostrophe in the hotspot name, Maximize Compatibility on, and keeping the clip's WiFi awake so Losant stopped timing it out."],
             img=("img/updo/workflow.jpg", "Losant workflow that sends clip answers back to the bag charm", "Losant workflow that sends the clip's answers to the bag charm")),
        dict(when="Remote Control", tag="Tech", title="Blynk and the Dashboard",
             text=["A Blynk app starts a round and picks the deck: food, slang, brands, memes, emotions, Christmas or celebrities. The Losant dashboard graphs score and passes and shows the current score."],
             pair=[("img/updo/blynk.jpg", "Blynk app with a Start Round button and deck menu", "Blynk"), ("img/updo/dashboard.jpg", "Losant dashboard with a score graph and current score", "Losant dashboard")]),
        dict(when="Making It Wearable", tag="Design", title="The Bow",
             text=["I wrapped the clip in a pink and green fabric bow and put the bag charm in a pink pouch with beads and keycaps on the chain."],
             pair=[("img/updo/fabric.jpg", "Cutting pink and green fabric", "Cutting fabric"), ("img/updo/supplies.jpg", "Pink and green fabric with scissors and tape", "Fabric and tape")]),
        dict(when="Final", tag="Product", title="Updo Clip",
             text=["One clip, one bag charm, and a full round of Heads Up on your head."],
             pair=[("img/updo/wearing.jpg", "Wearing the clip and holding the bag charm", "Wearing it"), ("img/updo/playing.jpg", "Playing Heads Up with the clip", "Playing")]),
    ],
    evo=[("img/updo/evo-breadboard.jpg", "Breadboard", "Game logic on the Photon 2"),
         ("img/updo/evo-inprogress.jpg", "In Progress", "Clip running, bow still coming together"),
         ("img/updo/evo-v1.jpg", "Version 1", "Ready to start a round")],
    reflect=[("What worked", "Splitting the jobs. Once the Photon ran the whole game and the clip only showed words and read the tilt, everything got simpler to debug."),
             ("What I'd do differently", "The goal was 2 clips, and I only got 1 done. I'd lock down the cloud connection earlier, since that's where most of my time went."),
             ("What's next", "I want to keep working on Updo Clips after the class ends.")],
    next=("the-hangout.html", "The Hangout"),
    foot="TAC-348 · Making Smart Devices",
)

for p in (BART, FEE, BRANCH, HIND, BITE, UPDO, HANG, ERUCA, TABLE):
    page(p)
