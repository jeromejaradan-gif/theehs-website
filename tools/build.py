"""Builds theehs.com static pages into the repo folder given as argv[1]."""
import sys, os, html, datetime, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extra import TALKS, GLOSSARY, MORE_ARTICLES
from extra3 import ARTICLES3
from extra4 import ARTICLES4
from extra6 import ARTICLES6
from extra7 import ARTICLES7
from extra8 import ARTICLES8
from extra9 import ARTICLES9
from extra5 import QUESTIONS, AUTHOR, CREDS
from extra2 import HUBS, REGULATORS, TEMPLATES, INSPECTION, INCIDENT, HOTWORK, CALENDAR
OUT = sys.argv[1]
SITE = "https://theehs.com"
DISC = "https://github.com/jeromejaradan-gif/theehs-website/discussions"
QA = DISC + "/categories/q-a"
NEWQ = DISC + "/new?category=q-a"
EMAIL = "jerome@theehs.com"
TODAY = datetime.date.today().isoformat()

LOGO = '''<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0f3d2e"/><path d="M8 27c0-8 5-13 12-13s12 5 12 13z" fill="#f5b700"/><rect x="18" y="13" width="4" height="14" rx="1.5" fill="#d99a00"/><rect x="6" y="26" width="28" height="4" rx="2" fill="#c98f00"/><path d="M24 30c0-9 5-15 13-16 0 9-5 15-13 16z" fill="#2fa36e"/></svg>'''

NAV = [("Community", "/community/"), ("Topics", "/topics/"), ("Articles", "/articles/"), ("Toolbox talks", "/toolbox-talks/"),
       ("Templates", "/templates/"), ("Calculators", "/calculators/"), ("Resources", "/resources/"), ("Exams", "/exams/")]

ICONS = {
 "qa": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M9 9h6M9 13h4"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
 "calc": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 19h2M12 19h4"/>',
 "cap": '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
 "pen": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 "leaf": '<path d="M11 20A7 7 0 0 1 4 13c0-6 6-10 16-10 0 10-4 16-10 16z"/><path d="M4 21c4-6 8-9 12-11"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
}
def ico(k): return f'<div class="ico"><svg viewBox="0 0 24 24">{ICONS[k]}</svg></div>'
e = html.escape

def page(path, title, desc, body, active=None, ld=None):
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u == active else ""}>{n}</a>' for n, u in NAV)
    url = SITE + path
    ldtag = f'\n<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="The EHS community">
<meta property="og:image" content="{SITE}/assets/og.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f3d2e">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">{ldtag}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="/">{LOGO}<span>The <b>EHS</b> community</span></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{nav}<form class="hsearch" action="/search/" role="search"><input type="search" name="q" placeholder="Search" aria-label="Search the site"></form><a class="btn p sm" href="{NEWQ}">Ask a question</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="cols">
<div><a class="logo" href="/" style="color:#fff">{LOGO}<span>The EHS community</span></a><p style="margin-top:14px;max-width:34ch">A peer community for health, safety, environment and sustainability professionals.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h4>Community</h4><ul><li><a href="{QA}">Questions &amp; answers</a></li><li><a href="{NEWQ}">Ask a question</a></li><li><a href="{DISC}">All discussions</a></li></ul></div>
<div><h4>Learn</h4><ul><li><a href="/articles/">Articles</a></li><li><a href="/resources/">Resources</a></li><li><a href="/toolbox-talks/">Toolbox talks</a></li><li><a href="/calculators/">Calculators</a></li><li><a href="/glossary/">Glossary</a></li><li><a href="/templates/">Templates</a></li><li><a href="/exams/">Exams &amp; qualifications</a></li></ul></div>
<div><h4>About</h4><ul><li><a href="/about/">About us</a></li><li><a href="/about/#guidelines">Community guidelines</a></li><li><a href="/about/#contact">Contact</a></li><li><a href="/regulators/">Regulators worldwide</a></li><li><a href="/calendar/">Safety calendar</a></li></ul></div>
</div>
<div class="legal"><span>© <span data-year></span> The EHS community · theehs.com</span><span>Information on this site is general guidance. Always check the law and standards that apply where you work.</span></div>
</div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    if path.endswith(".html"):
        fn = os.path.join(OUT, path.lstrip("/"))
    else:
        d = os.path.join(OUT, path.strip("/")); os.makedirs(d, exist_ok=True); fn = os.path.join(d, "index.html")
    with open(fn, "w") as f:
        f.write(doc)

# ---------------- content ----------------
ARTICLES = [
 dict(slug="leading-and-lagging-indicators", title="Leading and lagging indicators: measuring safety before someone gets hurt",
  topic="Safety", mins=7, desc="Why injury rates alone can't tell you how safe a site is, and how to build a balanced set of leading and lagging indicators.",
  body='''
<p>Ask most organisations how safe they are and they will quote an injury rate: TRIR, LTIFR, days since the last lost-time injury. These <strong>lagging indicators</strong> matter, but they only count harm that has already happened. On a well-run site they are small, noisy numbers, and a year without a recordable can hide a serious incident waiting to happen.</p>
<p><strong>Leading indicators</strong> measure the activities and conditions that prevent harm. Used together with lagging measures, they give leaders something they can act on before anyone is hurt.</p>
<h2>What counts as a leading indicator</h2>
<p>A good leading indicator measures something that, if it improves, should reduce the chance of harm. Common examples:</p>
<ul>
<li>Percentage of planned inspections and audits completed on time</li>
<li>Corrective actions closed by their due date, and how many are overdue</li>
<li>Near misses and hazard observations reported per 100 workers</li>
<li>Permit-to-work checks passed at the first field verification</li>
<li>Training completion for critical tasks (work at height, confined space, hot work)</li>
<li>Leadership site visits that included a conversation with the workforce</li>
<li>Critical controls verified, for example guarding, gas detection or fall arrest</li>
</ul>
<h2>Lagging indicators still have a place</h2>
<table><thead><tr><th>Indicator</th><th>Formula</th><th>Use</th></tr></thead><tbody>
<tr><td>TRIR</td><td>Recordable cases × 200,000 ÷ hours worked</td><td>Common in the US and with US clients</td></tr>
<tr><td>LTIFR</td><td>Lost-time injuries × 1,000,000 ÷ hours worked</td><td>Common in India, the GCC, the UK and Australia</td></tr>
<tr><td>Severity rate</td><td>Days lost × base ÷ hours worked</td><td>Shows how serious injuries are, not just how many</td></tr>
</tbody></table>
<p>Use the <a href="/calculators/">incident rate calculator</a> to work these out for your own hours. Always state which base you used: a rate on 200,000 hours and a rate on 1,000,000 hours differ by a factor of five.</p>
<h2>Five rules for indicators that work</h2>
<ol>
<li><strong>Link each one to a risk.</strong> If falls from height are your biggest risk, measure the controls for falls, not generic activity.</li>
<li><strong>Measure quality, not just quantity.</strong> Fifty rushed inspections tell you less than ten good ones. Sample and score a few.</li>
<li><strong>Don't punish reporting.</strong> If near-miss numbers drop after a crackdown, you have probably lost information, not risk.</li>
<li><strong>Keep the list short.</strong> Five to eight indicators that leaders discuss monthly beat thirty that nobody reads.</li>
<li><strong>Act on the trend.</strong> Every indicator needs an owner and a threshold that triggers action.</li>
</ol>
<blockquote>Lagging indicators tell you whether you were lucky. Leading indicators tell you whether you are in control.</blockquote>
<h2>Watch out for serious-injury potential</h2>
<p>Minor injuries and fatalities often have different causes. A falling TRIR can sit alongside rising exposure to serious-injury-and-fatality (SIF) hazards. Classify near misses and incidents by their <em>potential</em> outcome, and track how many high-potential events had a failed critical control.</p>
<p>How does your organisation balance leading and lagging measures? <a href="{DISC}">Share your experience in the community.</a></p>'''),
 dict(slug="hierarchy-of-controls-in-practice", title="The hierarchy of controls in practice: moving beyond PPE",
  topic="Safety", mins=6, desc="How to apply elimination, substitution, engineering and administrative controls on real sites, with examples from construction and industry.",
  body='''
<p>Every safety professional can recite the hierarchy of controls. Fewer apply it rigorously. Under pressure to start work, teams jump to what is fastest to put in place: a toolbox talk, a sign, a pair of gloves. The hierarchy exists because those measures depend on people getting it right every time.</p>
<h2>The five levels</h2>
<table><thead><tr><th>Level</th><th>What it means</th><th>Example</th></tr></thead><tbody>
<tr><td>Elimination</td><td>Remove the hazard completely</td><td>Assemble roof units at ground level and lift them into place</td></tr>
<tr><td>Substitution</td><td>Replace with something less hazardous</td><td>Water-based coatings instead of solvent-based ones</td></tr>
<tr><td>Engineering controls</td><td>Isolate people from the hazard</td><td>Edge protection, local exhaust ventilation, machine guarding</td></tr>
<tr><td>Administrative controls</td><td>Change the way people work</td><td>Permits to work, job rotation, exclusion zones, training</td></tr>
<tr><td>PPE</td><td>Protect the individual</td><td>Harnesses, respirators, hearing protection</td></tr>
</tbody></table>
<h2>Where the real gains are</h2>
<p>The biggest improvements happen at <strong>design and planning</strong>, when elimination and substitution are still cheap. Once steel is ordered and the method statement is approved, you are usually left with engineering and administrative controls.</p>
<ul>
<li>Join design reviews early and ask: can this task be done at ground level, off site or by a machine?</li>
<li>Challenge every hazardous substance on the register: is there a safer product that does the job?</li>
<li>Prefer collective protection (guardrails, nets) over personal protection (harnesses).</li>
</ul>
<h2>Combining controls</h2>
<p>Most real risks need several layers. Hot work in a plant room might combine removing combustibles (elimination of fuel), fire blankets and screens (engineering), a hot work permit with a fire watch (administrative) and flame-resistant clothing (PPE). Ask what happens if any one layer fails.</p>
<blockquote>If your risk assessment's main control is "be careful", it isn't finished.</blockquote>
<h2>A quick test for your next risk assessment</h2>
<ol>
<li>For each significant hazard, write the control level next to each control.</li>
<li>If the highest level is administrative or PPE, write down why elimination, substitution or engineering is not reasonably practicable.</li>
<li>Review that reasoning with someone who will do the work.</li>
</ol>
<p>Have a good example of designing a hazard out? <a href="{DISC}">Post it in the community.</a></p>'''),
 dict(slug="ehs-data-in-esg-reporting", title="Where safety meets sustainability: EHS data in ESG reporting",
  topic="Sustainability & ESG", mins=6, desc="Why EHS teams produce much of the data behind ESG reports, which frameworks use it, and how to make that data audit-ready.",
  body='''
<p>Sustainability reports are only as good as the data behind them. For the environmental and social pillars of ESG, a large share of that data starts life in EHS systems: incident logs, energy and fuel records, waste manifests, training registers and health surveillance.</p>
<h2>What ESG frameworks ask EHS for</h2>
<table><thead><tr><th>Area</th><th>Typical disclosures</th><th>Where it comes from</th></tr></thead><tbody>
<tr><td>Occupational health and safety</td><td>Fatalities, recordable injuries, injury rates, hours worked, management system coverage</td><td>Incident reporting, HR hours, ISO 45001 scope</td></tr>
<tr><td>Energy and emissions</td><td>Fuel and electricity use, Scope 1 and 2 emissions</td><td>Utility bills, fuel logs, generator records</td></tr>
<tr><td>Waste and water</td><td>Waste by type and disposal route, water withdrawal</td><td>Waste manifests, meter readings</td></tr>
<tr><td>Training and people</td><td>Safety training hours, worker consultation</td><td>Training records, committee minutes</td></tr>
</tbody></table>
<p>The <a href="https://www.globalreporting.org/standards/">GRI Standards</a> include a dedicated occupational health and safety standard (GRI 403). In India, SEBI's Business Responsibility and Sustainability Report (BRSR) asks listed companies for safety metrics such as LTIFR and fatalities, alongside energy, emissions, water and waste. The <a href="https://ghgprotocol.org">GHG Protocol</a> sets the method for emissions accounting.</p>
<h2>Making EHS data audit-ready</h2>
<ul>
<li><strong>Define every metric.</strong> Write down what counts as a recordable injury, whose hours are included (contractors?), and which rate base you use.</li>
<li><strong>Keep the evidence.</strong> Investigation reports, meter photos, invoices and manifests should be traceable from the reported number.</li>
<li><strong>Use one source of truth.</strong> Monthly spreadsheets emailed between sites create versions that don't reconcile.</li>
<li><strong>Review before you publish.</strong> A second person should check totals, units and emission factors.</li>
</ul>
<h2>The opportunity for EHS professionals</h2>
<p>ESG reporting brings EHS data in front of boards and investors. Professionals who understand both worlds can show that safety and environmental performance are business issues, not just compliance costs. Try the <a href="/calculators/#carbon">carbon footprint calculator</a> for a first estimate of Scope 1 and 2 emissions.</p>
<p>Working on BRSR, GRI or CSRD reporting? <a href="{DISC}">Ask the community how others handle it.</a></p>'''),
]
ARTICLES += MORE_ARTICLES + ARTICLES3 + ARTICLES4 + ARTICLES6 + ARTICLES7 + ARTICLES8 + ARTICLES9

RESOURCES = [
 ("Standards & law","ILO: Occupational safety and health","International Labour Organization","Conventions, codes of practice and global statistics.","https://www.ilo.org/topics-and-sectors/safety-and-health-work"),
 ("Standards & law","OSHA regulations and guidance","US Department of Labor","US standards, interpretations and free publications.","https://www.osha.gov"),
 ("Standards & law","ISO 45001 occupational health and safety","ISO","Overview of the international standard for OH&S management systems.","https://www.iso.org/iso-45001-occupational-health-and-safety.html"),
 ("Standards & law","ISO 14001 environmental management","ISO","Overview of the environmental management system standard.","https://www.iso.org/iso-14001-environmental-management.html"),
 ("Guides","HSE (UK) guidance and free publications","Health and Safety Executive","Risk assessment, work at height, COSHH, noise and more.","https://www.hse.gov.uk"),
 ("Guides","NIOSH Pocket Guide to Chemical Hazards","NIOSH / CDC","Exposure limits and properties for hundreds of chemicals.","https://www.cdc.gov/niosh/npg/"),
 ("Guides","EU-OSHA publications","European Agency for Safety and Health at Work","Guides, case studies and e-tools on workplace risks.","https://osha.europa.eu/en/publications"),
 ("Guides","WHO occupational health","World Health Organization","Global guidance on workers' health.","https://www.who.int/health-topics/occupational-health"),
 ("Templates","HSE (UK) risk assessment template and examples","Health and Safety Executive","A simple template and worked examples for small businesses.","https://www.hse.gov.uk/simple-health-safety/risk/index.htm"),
 ("Templates","OSHA Safe + Sound: safety programme tools","US Department of Labor","Free tools for building a safety and health programme.","https://www.osha.gov/safeandsound"),
 ("Sustainability","GRI Standards","Global Reporting Initiative","Free download of the sustainability reporting standards, including GRI 403.","https://www.globalreporting.org/standards/"),
 ("Sustainability","GHG Protocol standards and tools","GHG Protocol","The reference method for Scope 1, 2 and 3 emissions.","https://ghgprotocol.org"),
 ("Sustainability","IFRS Sustainability Disclosure Standards","IFRS Foundation / ISSB","IFRS S1 and S2 sustainability and climate disclosures.","https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/"),
 ("Exam prep","BCSP: certifications and exam blueprints","BCSP","Official blueprints and eligibility for ASP, CSP, SMP and more.","https://www.bcsp.org"),
 ("Exam prep","NEBOSH qualifications","NEBOSH","Syllabus guides for IGC, International Diploma and more.","https://www.nebosh.org.uk"),
]

EXAMS = [
 ("Safety","ASP®: Associate Safety Professional","BCSP","Entry-level professional credential and the usual stepping stone to the CSP.","https://www.bcsp.org"),
 ("Safety","CSP®: Certified Safety Professional","BCSP","Senior safety credential. Needs a bachelor's degree, safety experience and a qualifying credential such as the ASP.","https://www.bcsp.org"),
 ("Safety","SMP®: Safety Management Professional","BCSP","Management-focused credential for professionals leading safety programmes.","https://www.bcsp.org"),
 ("Safety","CHST® and OHST®","BCSP","Construction health and safety, and occupational health and safety technologist credentials.","https://www.bcsp.org"),
 ("Safety","NEBOSH International General Certificate","NEBOSH","Widely required foundation qualification for safety officers, especially in the GCC and India.","https://www.nebosh.org.uk"),
 ("Safety","NEBOSH International Diploma","NEBOSH","Level 6 qualification for professionals moving into HSE management; a common route to chartered IOSH membership.","https://www.nebosh.org.uk"),
 ("Safety","IOSH membership (Tech, Grad, CMIOSH)","IOSH","Professional membership pathway to Chartered status, with continuing professional development.","https://iosh.com"),
 ("Health & hygiene","BOHS modules and certificates","BOHS","Practical occupational hygiene modules, for example measurement of hazardous substances, noise and asbestos.","https://www.bohs.org"),
 ("Health & hygiene","CIH: Certified Industrial Hygienist","BGC (formerly ABIH)","Senior industrial hygiene credential with degree, experience and exam requirements.","https://gobgc.org"),
 ("Auditing","ISO 45001 / ISO 14001 Lead Auditor","CQI and IRCA certified courses","Lead auditor courses for occupational health and safety and environmental management systems.","https://www.quality.org"),
 ("Sustainability & ESG","GRI Certified Sustainability Professional","GRI Academy","Training and certification in reporting with the GRI Standards.","https://www.globalreporting.org"),
 ("Sustainability & ESG","IEMA qualifications and membership","IEMA","Environment and sustainability courses and professional membership grades.","https://www.iema.net"),
]

HERO_SVG = '''<svg class="emb" viewBox="0 0 480 360" role="img" aria-label="A hard hat and a leaf in conversation">
<defs><linearGradient id="hh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd34d"/><stop offset="1" stop-color="#f0a800"/></linearGradient>
<linearGradient id="lf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6fe0a8"/><stop offset="1" stop-color="#1f8a5b"/></linearGradient></defs>
<ellipse cx="240" cy="330" rx="200" ry="16" fill="#0a2a20"/>
<g><rect x="20" y="30" width="200" height="96" rx="20" fill="#fff"/><path d="M70 126l-10 32 42-32z" fill="#fff"/>
<text x="120" y="92" text-anchor="middle" font-family="Archivo,sans-serif" font-weight="800" font-size="40" fill="#0f3d2e">Ask</text></g>
<g><rect x="270" y="10" width="190" height="88" rx="20" fill="#e8590c"/><path d="M400 98l12 30-38-30z" fill="#e8590c"/>
<text x="365" y="68" text-anchor="middle" font-family="Archivo,sans-serif" font-weight="800" font-size="38" fill="#fff">Share</text></g>
<path d="M70 290c0-76 50-122 114-122s114 46 114 122z" fill="url(#hh)"/>
<path d="M70 290c0-76 50-122 114-122 12 0 24 2 34 6-50 18-80 62-80 116z" fill="#ffe08a" opacity=".6"/>
<rect x="170" y="164" width="28" height="126" rx="8" fill="#d99a00"/>
<rect x="42" y="284" width="290" height="26" rx="13" fill="#c98f00"/>
<path d="M318 312c-8-86 36-150 130-162 8 92-36 152-130 162z" fill="url(#lf)"/>
<path d="M326 304c26-48 60-88 112-144" stroke="#0f3d2e" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M370 250l-26-8M392 222l-24-10M412 196l-20-12" stroke="#0f3d2e" stroke-width="3" stroke-linecap="round" opacity=".6"/>
</svg>'''

def disc(s): return s.replace("{DISC}", DISC)

# ---------------- pages ----------------
def home():
    arts = "".join(f'''<a class="card" href="/articles/{a["slug"]}/"><span class="tag">{e(a["topic"])}</span><h3>{e(a["title"])}</h3><p>{e(a["desc"])}</p><span class="more">Read · {a["mins"]} min</span></a>''' for a in ARTICLES[-3:][::-1])
    body = f'''
<section class="hero"><div class="wrap">
<div>
<div class="eyebrow" style="color:#ffb98c">Health · Safety · Environment · Sustainability</div>
<h1>The professional community for EHS and sustainability practitioners</h1>
<p class="lead">Ask questions and get answers from people who have done the work. Read practical articles, download trusted resources, run quick calculations and plan your next qualification.</p>
<div class="row"><a class="btn p" href="{NEWQ}">Ask a question</a><a class="btn ghost" href="/community/">Explore the community</a></div>
<div class="trust"><div><b>{len(RESOURCES)}+</b><span>trusted resources</span></div><div><b>{len(TALKS)}</b><span>toolbox talks</span></div><div><b>9</b><span>free calculators</span></div><div><b>{len(REGULATORS)}</b><span>regulators listed</span></div></div>
</div>
{HERO_SVG}
</div></section>

<section class="band"><div class="wrap">
<div class="sechead"><div><div class="eyebrow">Everything in one place</div><h2>Built for people who keep workplaces safe</h2></div></div>
<div class="grid">
<a class="card" href="/community/">{ico("qa")}<h3>Community Q&amp;A</h3><p>Ask anything from permit systems to ISO audits. The best answers are upvoted to the top.</p><span class="more">Join the conversation →</span></a>
<a class="card" href="/articles/">{ico("pen")}<h3>Articles &amp; blog</h3><p>Lessons learned, how-to guides and opinion written by practitioners.</p><span class="more">Read articles →</span></a>
<a class="card" href="/resources/">{ico("doc")}<h3>Resources</h3><p>Standards, guidance, templates and reporting frameworks from trusted sources.</p><span class="more">Browse resources →</span></a>
<a class="card" href="/calculators/">{ico("calc")}<h3>Calculators</h3><p>Incident rates, noise dose, exposure TWA, carbon footprint and ladder setup.</p><span class="more">Open calculators →</span></a>
<a class="card" href="/exams/">{ico("cap")}<h3>Exams &amp; qualifications</h3><p>BCSP, NEBOSH, IOSH, industrial hygiene, auditing and ESG credentials explained.</p><span class="more">Plan your path →</span></a>
<a class="card" href="/topics/">{ico("leaf")}<h3>Topic hubs</h3><p>Work at height, fire, confined spaces, chemicals, heat, ergonomics, ESG and more, all in one place.</p><span class="more">Explore topics →</span></a>
<a class="card" href="/templates/">{ico("doc")}<h3>Free templates</h3><p>Risk assessment, JSA, inspection checklist, incident report and more. Fill in and print.</p><span class="more">Get templates →</span></a>
<a class="card" href="/toolbox-talks/">{ico("shield")}<h3>Toolbox talks</h3><p>{len(TALKS)} ready-to-deliver briefings with key points and crew questions. Print and use today.</p><span class="more">Open the library →</span></a>
</div></div></section>

<section class="band soft"><div class="wrap feature">
<div><div class="eyebrow">Community Q&amp;A</div><h2>Real questions, answered by practitioners</h2>
<p class="lead">Like Quora or Stack Overflow, but for EHS. Ask a question, answer others, upvote what helps, and mark the answer that solved your problem.</p>
<ul class="ticks"><li>Upvotes push the most useful answers to the top</li><li>Mark the best answer so others find it fast</li><li>Search years of shared experience</li><li>Free to join with a GitHub account (email sign-up)</li></ul>
<div class="row"><a class="btn g" href="{NEWQ}">Ask a question</a><a class="btn" href="{QA}">Browse questions</a></div></div>
<div class="mock" aria-hidden="true"><div class="bar"><i></i><i></i><i></i></div>
<div class="mq"><div class="v">24</div><div><b>How often should lifting gear be thoroughly examined?</b><span>Safety · 6 answers · answered</span></div></div>
<div class="mq"><div class="v">17</div><div><b>Best way to start BRSR safety reporting from site data?</b><span>Sustainability &amp; ESG · 4 answers</span></div></div>
<div class="mq"><div class="v">12</div><div><b>CSP or NEBOSH Diploma first for a GCC career?</b><span>Careers · 9 answers · answered</span></div></div>
<div class="mq"><div class="v">9</div><div><b>Noise survey: which dose criteria for a 12-hour shift?</b><span>Health &amp; hygiene · 3 answers</span></div></div>
<p class="mut" style="padding:0 18px 14px;margin:0">Illustration of the Q&amp;A layout</p></div>
</div></section>

<section class="band"><div class="wrap">
<div class="sechead"><div><div class="eyebrow">From the blog</div><h2>Latest articles</h2></div><a class="btn" href="/articles/">All articles</a></div>
<div class="grid">{arts}</div></div></section>

<section class="band green"><div class="wrap cta">
<div><h2 style="color:#fff">Share what you know. Learn what others have learned.</h2><p class="lead">Every safe site has lessons worth passing on. Ask your first question or write an article for the community.</p></div>
<div class="row"><a class="btn p" href="{NEWQ}">Ask a question</a><a class="btn ghost" href="/about/#contribute">Write for us</a></div>
</div></section>'''
    page("/", "The EHS community: health, safety, environment and sustainability professionals", "A professional community for EHS and sustainability practitioners: Q&A, articles, free resources, calculators and a guide to safety qualifications.", body, "/", ld={"@context":"https://schema.org","@type":"Organization","name":"The EHS community","url":SITE,"logo":SITE+"/assets/apple-touch-icon.png","email":EMAIL,"founder":{"@type":"Person","name":"Jerome Jacob Aradan"}})

def community():
    cats = [("q-a","Questions &amp; answers","Ask a specific question and mark the answer that solves it. Upvotes rank the answers.","qa"),
            ("general","General discussion","Open conversation about safety, health, environment and sustainability.","users"),
            ("ideas","Ideas","Suggest topics, resources or features for the community.","leaf"),
            ("show-and-tell","Share your work","Show a toolkit, campaign, dashboard or improvement you're proud of.","shield")]
    cards = "".join(f'<a class="card" href="{DISC}/categories/{s}">{ico(i)}<h3>{t}</h3><p>{d}</p><span class="more">Open →</span></a>' for s,t,d,i in cats)
    qcards = "".join(f'<a class="card" href="/community/q/{q["slug"]}/"><span class="tag">{e(q["topic"])}</span><h3>{e(q["q"])}</h3><p>{e(q["detail"])}</p><span class="more">Read answer →</span></a>' for q in QUESTIONS)
    body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Community</div>
<h1>Community Q&amp;A</h1><p class="lead">Ask, answer and upvote. Our forum runs on GitHub Discussions, which gives you threaded answers, upvotes and accepted answers, and keeps every conversation searchable.</p>
<div class="row" style="margin-top:20px"><a class="btn p" href="{NEWQ}">Ask a question</a><a class="btn ghost" href="{QA}">Browse questions</a></div></div></section>
<section class="band"><div class="wrap">
<div class="sechead"><h2>Discussion spaces</h2></div>
<div class="grid">{cards}</div></div></section>
<section class="band"><div class="wrap">
<div class="sechead"><h2>Answered questions</h2></div>
<div class="grid">{qcards}</div></div></section>
<section class="band soft"><div class="wrap g2">
<div><h2>How to join in three steps</h2><ol class="prose" style="font-size:17px"><li><strong>Create a free GitHub account</strong> with your email at <a href="https://github.com/signup">github.com/signup</a>. It takes about a minute.</li><li><strong>Open a discussion space</strong> above, or click <em>Ask a question</em>.</li><li><strong>Write a clear title,</strong> add your country, industry and what you've tried, and post.</li></ol></div>
<div class="card"><h3>Tips for questions that get great answers</h3><ul class="ticks" style="margin:12px 0 0"><li>Name the country or regulator: rules differ</li><li>Describe the task, site and people involved</li><li>Say what you've already checked</li><li>Remove company names and personal data</li><li>Mark the answer that helped, and say thanks</li></ul></div>
</div></section>'''
    page("/community/", "Community Q&A | The EHS community", "Ask and answer health, safety, environment and sustainability questions with upvotes and accepted answers.", body, "/community/")
    for q in QUESTIONS:
        others = "".join(f'<li><a href="/community/q/{o["slug"]}/">{e(o["q"])}</a></li>' for o in QUESTIONS if o is not q)
        body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/community/">Community</a> / Question</div>
<span class="tag o">{e(q["topic"])}</span><h1>{e(q["q"])}</h1><p class="lead">{e(q["detail"])}</p></div></section>
<section class="band"><div class="wrap artgrid">
<article class="prose"><h2>Answer</h2>
<div class="byline"><div class="av">JA</div><div><strong>{e(AUTHOR)}</strong><br><span style="font-size:.9em">{e(CREDS)}</span></div></div>
{q["a"]}</article>
<aside class="aside"><div class="card"><h3>Have a different view?</h3><p>Add your answer or ask a follow-up in the community forum.</p><a class="btn p sm" style="margin-top:14px" href="{NEWQ}">Ask a question</a></div>
<div class="card" style="margin-top:18px"><h3>More questions</h3><ul style="padding-left:1.1em;margin:0">{others}</ul></div></aside>
</div></section>'''
        page(f'/community/q/{q["slug"]}/', f'{q["q"]} | The EHS community', q["detail"], body, "/community/", ld={"@context":"https://schema.org","@type":"QAPage","mainEntity":{"@type":"Question","name":q["q"],"text":q["detail"],"answerCount":1,"datePublished":q["date"],"acceptedAnswer":{"@type":"Answer","text":re.sub("<[^>]+>"," ",q["a"]).strip()[:1500],"datePublished":q["date"],"author":{"@type":"Person","name":AUTHOR},"url":SITE+f'/community/q/{q["slug"]}/'}}})

def articles():
    topics = sorted(set(a["topic"] for a in ARTICLES))
    chips = '<button class="chip" type="button" data-f="All" aria-pressed="true">All</button>' + "".join(f'<button class="chip" type="button" data-f="{e(t)}" aria-pressed="false">{e(t)}</button>' for t in topics)
    cards = "".join(f'''<a class="card art-item" data-cat="{e(a["topic"])}" href="/articles/{a["slug"]}/"><span class="tag">{e(a["topic"])}</span><h3>{e(a["title"])}</h3><p>{e(a["desc"])}</p><span class="more">Read · {a["mins"]} min</span></a>''' for a in ARTICLES)
    body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Articles</div><h1>Articles &amp; blog</h1><p class="lead">Practical writing on safety, health, environment and sustainability from people who do the work.</p></div></section>
<section class="band"><div class="wrap" data-filter=".art-item">
<div class="chips">{chips}</div>
<div class="grid">{cards}</div>
<div class="card" style="margin-top:28px;border-left:5px solid var(--acc)"><h3>Write for the community</h3><p>Share a lesson learned, a how-to or a case study. Email your draft to <a href="mailto:{EMAIL}">{EMAIL}</a> and we'll help you publish it.</p></div>
</div></section>'''
    page("/articles/", "Articles | The EHS community", "Practical articles on safety, health, environment and sustainability.", body, "/articles/")
    for a in ARTICLES:
        others = "".join(f'<li><a href="/articles/{o["slug"]}/">{e(o["title"])}</a></li>' for o in ARTICLES if o is not a)
        body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/articles/">Articles</a></div>
<span class="tag o">{e(a["topic"])}</span><h1>{e(a["title"])}</h1><p class="lead">{e(a["desc"])}</p>
<div class="byline"><div class="av">EHS</div><div>The EHS community editorial team · {a["mins"]} min read</div></div></div></section>
<section class="band"><div class="wrap artgrid">
<article class="prose">{disc(a["body"])}</article>
<aside class="aside"><div class="card"><h3>Discuss this article</h3><p>Questions or a different view? Start a thread in the community.</p><a class="btn p sm" style="margin-top:14px" href="{NEWQ}">Ask a question</a></div>
<div class="card" style="margin-top:18px"><h3>More articles</h3><ul style="padding-left:1.1em;margin:0">{others}</ul></div></aside>
</div></section>'''
        page(f'/articles/{a["slug"]}/', f'{a["title"]} | The EHS community', a["desc"], body, "/articles/", ld={"@context":"https://schema.org","@type":"Article","headline":a["title"],"description":a["desc"],"author":{"@type":"Organization","name":"The EHS community"},"publisher":{"@type":"Organization","name":"The EHS community"},"mainEntityOfPage":SITE+f'/articles/{a["slug"]}/'} if not a.get("faq") else [
            {"@context":"https://schema.org","@type":"Article","headline":a["title"],"description":a["desc"],"author":{"@type":"Organization","name":"The EHS community"},"publisher":{"@type":"Organization","name":"The EHS community"},"mainEntityOfPage":SITE+f'/articles/{a["slug"]}/'},
            {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q, t in a["faq"]]}])

def resources():
    cats = []
    for r in RESOURCES:
        if r[0] not in cats: cats.append(r[0])
    chips = '<button class="chip" type="button" data-f="All" aria-pressed="true">All</button>' + "".join(f'<button class="chip" type="button" data-f="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in cats)
    cards = "".join(f'''<a class="card res-item" data-cat="{e(c)}" href="{u}" target="_blank" rel="noopener"><span class="tag">{e(c)}</span><h3>{e(t)}</h3><p>{e(d)}</p><p class="mut" style="margin-top:10px">{e(s)} ↗</p></a>''' for c,t,s,d,u in RESOURCES)
    body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Resources</div><h1>Resources &amp; downloads</h1><p class="lead">Standards, guidance, templates and reporting frameworks from regulators and recognised bodies, all free to access.</p></div></section>
<section class="band"><div class="wrap" data-filter=".res-item">
<div class="row" style="margin-bottom:16px"><input class="search" type="search" placeholder="Search resources" aria-label="Search resources"></div>
<div class="chips">{chips}</div>
<div class="grid">{cards}</div><p class="none card" hidden>No resources match your search.</p>
<div class="g2" style="margin-top:28px"><a class="card" href="/regulators/"><h3>Regulators worldwide →</h3><p>Official OSH and environment regulators in India, the GCC, UK, EU, US, Australia and more.</p></a><a class="card" href="/calendar/"><h3>Safety calendar →</h3><p>Key awareness days and seasonal rules for planning campaigns.</p></a></div>
<div class="card" style="margin-top:18px;border-left:5px solid var(--acc)"><h3>Suggest a resource</h3><p>Know a free, high-quality template, guide or tool? <a href="{DISC}/categories/ideas">Suggest it in the community</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>
</div></section>'''
    page("/resources/", "Resources | The EHS community", "Free EHS and sustainability resources: standards, guidance, templates and reporting frameworks.", body, "/resources/")

def calculators():
    body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Calculators</div><h1>EHS &amp; sustainability calculators</h1><p class="lead">Quick, free checks for everyday work. Results are estimates: confirm the method your regulator, client or reporting framework requires.</p></div></section>
<section class="band soft"><div class="wrap" id="calcs">
<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(min(100%,360px),1fr));align-items:start">
<div class="card calc" id="rates"><h3>Incident rates</h3><p>TRIR, LTIFR, DART and severity rate.</p>
<div class="f2"><div><label for="h">Hours worked</label><input id="h" type="number" min="0" value="500000"></div><div><label for="base">Rate base</label><select id="base"><option value="200000">200,000 h (OSHA)</option><option value="1000000">1,000,000 h</option></select></div>
<div><label for="rec">Recordable cases</label><input id="rec" type="number" min="0" value="3"></div><div><label for="lti">Lost-time injuries</label><input id="lti" type="number" min="0" value="1"></div>
<div><label for="dart">DART cases</label><input id="dart" type="number" min="0" value="2"></div><div><label for="days">Days lost</label><input id="days" type="number" min="0" value="12"></div></div>
<div class="res" id="o1"></div></div>
<div class="card calc" id="noise"><h3>Noise dose &amp; 8-hour TWA</h3><p>Enter each sound level and the hours spent at it.</p>
<label for="crit">Criteria</label><select id="crit"><option value="osha">OSHA PEL: 90 dBA, 5 dB exchange rate</option><option value="niosh">NIOSH REL: 85 dBA, 3 dB exchange rate</option></select>
<div class="f2" style="margin-top:10px"><span class="mut">Level (dBA)</span><span class="mut">Hours</span></div><div id="nrows"></div>
<button class="btn sm add" type="button" data-add="n">Add a row</button><div class="res" id="o2"></div></div>
<div class="card calc" id="twa"><h3>8-hour TWA exposure</h3><p>Concentration and minutes for each sample.</p>
<div class="f2"><span class="mut">Concentration</span><span class="mut">Minutes</span></div><div id="crows"></div>
<button class="btn sm add" type="button" data-add="c">Add a row</button>
<label for="oel">Exposure limit (same units)</label><input id="oel" type="number" min="0" value="50"><div class="res" id="o3"></div></div>
<div class="card calc" id="carbon"><h3>Carbon footprint: Scope 1 &amp; 2</h3><p>Estimate emissions from fuel and electricity.</p>
<div class="f2"><div><label for="kwh">Electricity (kWh)</label><input id="kwh" type="number" min="0" value="120000"></div><div><label for="gef">Grid factor (kg CO₂/kWh)</label><input id="gef" type="number" min="0" step="0.001" value="0.71"></div>
<div><label for="dsl">Diesel (litres)</label><input id="dsl" type="number" min="0" value="8000"></div><div><label for="def">Diesel (kg CO₂e/L)</label><input id="def" type="number" min="0" step="0.01" value="2.68"></div>
<div><label for="lpg">LPG (kg)</label><input id="lpg" type="number" min="0" value="0"></div><div><label for="lef">LPG (kg CO₂e/kg)</label><input id="lef" type="number" min="0" step="0.01" value="2.94"></div></div>
<div class="res" id="o4"></div></div>
<div class="card calc" id="niosh"><h3>NIOSH lifting equation</h3><p>Recommended weight limit (RWL) and lifting index for a two-handed lift.</p>
<div class="f2"><div><label for="nl">Load weight (kg)</label><input id="nl" type="number" min="0" step="0.5" value="15"></div><div><label for="nh">Horizontal distance H (cm)</label><input id="nh" type="number" min="25" value="40"></div>
<div><label for="nv">Hand height at origin V (cm)</label><input id="nv" type="number" min="0" value="60"></div><div><label for="nd">Vertical travel D (cm)</label><input id="nd" type="number" min="25" value="50"></div>
<div><label for="na">Asymmetry angle A (°)</label><input id="na" type="number" min="0" max="135" value="30"></div><div><label for="nc">Coupling</label><select id="nc"><option value="1">Good</option><option value="0.95">Fair</option><option value="0.9">Poor</option></select></div>
<div><label for="nf">Frequency multiplier FM</label><input id="nf" type="number" min="0" max="1" step="0.01" value="1"></div></div>
<div class="res" id="o8"></div></div>
<div class="card calc" id="heat"><h3>Heat index</h3><p>Apparent temperature from air temperature and humidity (US NWS method).</p>
<div class="f2"><div><label for="ht">Air temperature (°C)</label><input id="ht" type="number" step="0.5" value="38"></div><div><label for="hr">Relative humidity (%)</label><input id="hr" type="number" min="0" max="100" value="55"></div></div>
<div class="res" id="o9"></div></div>
<div class="card calc" id="risk"><h3>Risk matrix (5 × 5)</h3><p>Rate likelihood and severity to get a risk level.</p>
<div class="f2"><div><label for="lk">Likelihood</label><select id="lk"><option value="1">1 · Rare</option><option value="2">2 · Unlikely</option><option value="3" selected>3 · Possible</option><option value="4">4 · Likely</option><option value="5">5 · Almost certain</option></select></div>
<div><label for="sv">Severity</label><select id="sv"><option value="1">1 · Negligible</option><option value="2">2 · Minor</option><option value="3">3 · Moderate</option><option value="4" selected>4 · Major</option><option value="5">5 · Catastrophic</option></select></div></div>
<div class="res" id="o6"></div></div>
<div class="card calc" id="fall"><h3>Fall clearance</h3><p>Minimum clearance needed below the anchor for a shock-absorbing lanyard.</p>
<div class="f2"><div><label for="fl">Lanyard length (m)</label><input id="fl" type="number" min="0" step="0.1" value="1.8"></div><div><label for="fd">Deceleration distance (m)</label><input id="fd" type="number" min="0" step="0.05" value="1.75"></div>
<div><label for="fh">D-ring to feet (m)</label><input id="fh" type="number" min="0" step="0.05" value="1.5"></div><div><label for="fs">Safety margin (m)</label><input id="fs" type="number" min="0" step="0.1" value="1"></div>
<div><label for="fa">Anchor height above feet (m)</label><input id="fa" type="number" step="0.1" value="1.5"></div><div><label for="fc">Clearance available below platform (m)</label><input id="fc" type="number" min="0" step="0.1" value="5"></div></div>
<div class="res" id="o7"></div></div>
<div class="card calc" id="ladder"><h3>Ladder setup: 1-in-4 rule</h3><p>Where to place the foot of a leaning ladder.</p>
<label for="lh">Height to the top support point (m)</label><input id="lh" type="number" min="0" step="0.1" value="4"><div class="res" id="o5"></div></div>
</div>
<p class="mut" style="margin-top:24px">Calculators run in your browser. Nothing you enter is sent or stored.</p>
</div></section>'''
    page("/calculators/", "EHS calculators: incident rates, noise dose, TWA, carbon | The EHS community", "Free calculators for TRIR, LTIFR, noise dose, 8-hour TWA exposure, Scope 1 and 2 emissions and ladder setup.", body, "/calculators/")

def exams():
    cats = []
    for x in EXAMS:
        if x[0] not in cats: cats.append(x[0])
    chips = '<button class="chip" type="button" data-f="All" aria-pressed="true">All</button>' + "".join(f'<button class="chip" type="button" data-f="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in cats)
    cards = "".join(f'''<div class="card ex-item" data-cat="{e(c)}"><span class="tag">{e(c)}</span><h3>{e(t)}</h3><p class="mut" style="margin-bottom:8px">{e(b)}</p><p>{e(d)}</p><div class="row" style="margin-top:14px"><a href="{u}" target="_blank" rel="noopener">Official site ↗</a><a href="{NEWQ}">Ask about it</a></div></div>''' for c,t,b,d,u in EXAMS)
    body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Exams</div><h1>Exams &amp; qualifications</h1><p class="lead">A map of the main credentials in safety, health and sustainability. Requirements change, so confirm eligibility with each awarding body before you apply.</p></div></section>
<section class="band"><div class="wrap" data-filter=".ex-item">
<div class="chips">{chips}</div>
<div class="grid">{cards}</div></div></section>
<section class="band soft"><div class="wrap g2">
<div><h2>Choosing your next step</h2><p>Most careers follow a pattern: a foundation certificate (such as the NEBOSH IGC), then a professional credential (ASP or CSP, the NEBOSH Diploma, chartered IOSH membership), then specialist credentials in hygiene, auditing or sustainability.</p><p>Ask the community which route fits your country and industry: requirements in the GCC, India, the UK and the US differ.</p><a class="btn g" href="{NEWQ}">Ask about your career path</a></div>
<div class="card" style="border-left:5px solid var(--acc)"><span class="tag o">Exam preparation</span><h3>Preparing for ASP, CSP or SMP?</h3><p>HSE Master runs live online exam-prep batches for BCSP credentials, plus CIT, CRSP and NVQ Level 6 and 7 support.</p><a class="btn p sm" style="margin-top:14px" href="https://hsemaster.in" target="_blank" rel="noopener">Visit hsemaster.in ↗</a></div>
</div></section>'''
    page("/exams/", "Safety and sustainability exams and qualifications | The EHS community", "Guide to BCSP, NEBOSH, IOSH, BOHS, CIH, ISO lead auditor, GRI and IEMA credentials.", body, "/exams/")

def about():
    body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / About</div><h1>About the EHS community</h1><p class="lead">A free, independent space where health, safety, environment and sustainability professionals help each other do better work.</p></div></section>
<section class="band"><div class="wrap g2">
<div class="prose" style="font-size:17px"><h2 style="margin-top:0">Why we exist</h2><p>Safety and sustainability professionals often work alone on a site or in a function, facing questions that someone else has already solved. The EHS community connects those people, so practical knowledge travels faster than incidents do.</p><p>We focus on what is useful at work: clear answers, trusted resources, quick tools and honest advice on careers and qualifications.</p>
<h2>Founder</h2><p><strong>Jerome Jacob Aradan</strong><br>Lead Trainer &amp; Programme Director, HSE Master<br>CSP® · SMP® · CMIOSH · NEBOSH IDip · CIT · TapRooT® Team Leader · BOHS M series</p><p>15+ years of OHSE experience across India and the GCC in construction, data centres, infrastructure and facilities management. Official BCSP and IOSH mentor.</p></div>
<div><div class="card" id="guidelines"><h3>Community guidelines</h3><ul class="ticks" style="margin:12px 0 0"><li>Be respectful and generous with what you know</li><li>Keep company-confidential details and personal data out of posts</li><li>Cite the regulation or standard you rely on</li><li>No spam, advertising or recruitment fees</li><li>Answers are peer advice, not a substitute for competent on-site judgement</li></ul></div>
<div class="card" id="contribute" style="margin-top:18px"><h3>Contribute</h3><p>Write an article, suggest a resource or volunteer as a moderator. Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>
<div class="card" id="contact" style="margin-top:18px"><h3>Contact</h3><p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div></div>
</div></section>'''
    page("/about/", "About | The EHS community", "About the EHS community, its founder and community guidelines.", body, "/about/")

def notfound():
    body = f'''<section class="phead"><div class="wrap"><h1>Page not found</h1><p class="lead">The page you were looking for has moved or doesn't exist.</p><div class="row" style="margin-top:20px"><a class="btn p" href="/">Go to the home page</a><a class="btn ghost" href="{QA}">Ask the community</a></div></div></section>'''
    page("/404.html", "Page not found | The EHS community", "Page not found.", body)

def toolbox():
    cats = []
    for t in TALKS:
        if t[2] not in cats: cats.append(t[2])
    chips = '<button class="chip" type="button" data-f="All" aria-pressed="true">All</button>' + "".join(f'<button class="chip" type="button" data-f="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in cats)
    cards = "".join(f'<a class="card tb-item" data-cat="{e(c)}" href="/toolbox-talks/{sl}/"><span class="tag">{e(c)}</span><h3>{e(t)}</h3><p>{e(w)}</p><span class="more">Open talk →</span></a>' for sl,t,c,w,k,q in TALKS)
    body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Toolbox talks</div><h1>Toolbox talk library</h1><p class="lead">Ready-to-deliver five-minute briefings for site teams. Each talk has the key points and questions to get your crew talking. Print or present from your phone.</p></div></section>
<section class="band"><div class="wrap" data-filter=".tb-item">
<div class="row" style="margin-bottom:16px"><input class="search" type="search" placeholder="Search talks" aria-label="Search toolbox talks"></div>
<div class="chips">{chips}</div><div class="grid">{cards}</div><p class="none card" hidden>No talks match your search.</p>
<div class="card" style="margin-top:28px;border-left:5px solid var(--acc)"><h3>Request a talk</h3><p>Need a topic we don't have yet? <a href="{DISC}/categories/ideas">Suggest it in the community</a>.</p></div></div></section>'''
    page("/toolbox-talks/", "Free toolbox talks for site safety briefings | The EHS community", "Free toolbox talks on work at height, hot work, confined spaces, heat stress, electrical safety, excavation, lifting and more.", body, "/toolbox-talks/")
    for sl,t,c,w,k,q in TALKS:
        pts = "".join(f"<li>{e(x)}</li>" for x in k)
        qs = "".join(f"<li>{e(x)}</li>" for x in q)
        body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/toolbox-talks/">Toolbox talks</a></div><span class="tag o">{e(c)}</span><h1>Toolbox talk: {e(t)}</h1><p class="lead">A five-minute briefing for site teams.</p></div></section>
<section class="band"><div class="wrap artgrid"><article class="prose">
<h2 style="margin-top:0">Why it matters</h2><p>{e(w)}</p>
<h2>Key points</h2><ol>{pts}</ol>
<h2>Ask the crew</h2><ul>{qs}</ul>
<h2>Close the talk</h2><p>Summarise the two or three points that matter most for today's work, answer questions, and record attendance on your site's toolbox talk register.</p>
<p class="mut">Adapt this talk to your site, your procedures and the law where you work.</p></article>
<aside class="aside"><div class="card"><h3>Use this talk</h3><p>Print it or present it from your phone.</p><button class="btn p sm" style="margin-top:14px" type="button" data-print>Print this talk</button></div>
<div class="card" style="margin-top:18px"><h3>More talks</h3><ul style="padding-left:1.1em;margin:0">{"".join(f'<li><a href="/toolbox-talks/{o[0]}/">{e(o[1])}</a></li>' for o in TALKS if o[0]!=sl)}</ul></div></aside></div></section>'''
        page(f"/toolbox-talks/{sl}/", f"Toolbox talk: {t} | The EHS community", f"Free five-minute toolbox talk on {t.lower()}: key points and questions for your crew.", body, "/toolbox-talks/")

def glossary():
    items = sorted(GLOSSARY, key=lambda x: x[0].lower())
    rows = "".join(f'<div class="card gl-item" data-cat="{e(t[0].upper())}" id="{e(t.lower().replace(" ","-").replace("/","").replace(",",""))}"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t,d in items)
    letters = sorted(set(t[0].upper() for t,_ in items))
    chips = '<button class="chip" type="button" data-f="All" aria-pressed="true">All</button>' + "".join(f'<button class="chip" type="button" data-f="{l}" aria-pressed="false">{l}</button>' for l in letters)
    body = f'''
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Glossary</div><h1>EHS &amp; ESG glossary</h1><p class="lead">{len(items)} key terms in health, safety, environment and sustainability, explained in plain language.</p></div></section>
<section class="band"><div class="wrap" data-filter=".gl-item">
<div class="row" style="margin-bottom:16px"><input class="search" type="search" placeholder="Search terms, e.g. LOTO" aria-label="Search glossary"></div>
<div class="chips">{chips}</div><div class="grid">{rows}</div><p class="none card" hidden>No terms match your search. <a href="{NEWQ}">Ask the community</a>.</p></div></section>'''
    page("/glossary/", "EHS and ESG glossary: safety and sustainability terms explained | The EHS community", "Plain-language definitions of key health, safety, environment and ESG terms, from ALARP to WBGT.", body, "/glossary/")

def hubs():
    tl={t[0]:t for t in TALKS}; al={a["slug"]:a for a in ARTICLES}; gl=dict(GLOSSARY)
    cards="".join(f'<a class="card" href="/topics/{h[0]}/"><h3>{e(h[1])}</h3><p>{e(h[2])}</p><span class="more">Explore →</span></a>' for h in HUBS)
    body=f"""
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Topics</div><h1>Topics</h1><p class="lead">Everything on one subject in one place: toolbox talks, articles, calculators, key terms and community questions.</p></div></section>
<section class="band"><div class="wrap"><div class="grid">{cards}</div></div></section>"""
    page("/topics/","Health, safety and sustainability topics | The EHS community","Topic hubs for work at height, fire, confined spaces, chemicals, noise, heat stress, electrical, construction, ergonomics, management systems and ESG.",body,"/topics/")
    for slug,title,intro,talks,arts,terms,calcs in HUBS:
        T="".join(f'<a class="card" href="/toolbox-talks/{tl[x][0]}/"><span class="tag">Toolbox talk</span><h3>{e(tl[x][1])}</h3><p>{e(tl[x][3])}</p></a>' for x in talks if x in tl)
        A="".join(f'<a class="card" href="/articles/{x}/"><span class="tag">Article</span><h3>{e(al[x]["title"])}</h3><p>{e(al[x]["desc"])}</p></a>' for x in arts if x in al)
        C="".join(f'<a class="card" href="/calculators/#{a}"><span class="tag o">Calculator</span><h3>{e(n)}</h3></a>' for a,n in calcs)
        G="".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(gl[t])}</p></div>' for t in terms if t in gl)
        sec=lambda h,c:f'<h2 style="margin:40px 0 18px">{h}</h2><div class="grid">{c}</div>' if c else ""
        body=f"""
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/topics/">Topics</a></div><h1>{e(title)}</h1><p class="lead">{e(intro)}</p>
<div class="row" style="margin-top:20px"><a class="btn p" href="{NEWQ}">Ask about {e(title.lower())}</a><a class="btn ghost" href="{QA}">Browse questions</a></div></div></section>
<section class="band"><div class="wrap">{sec("Toolbox talks",T)}{sec("Articles",A)}{sec("Calculators",C)}{sec("Key terms",G)}
<div class="card" style="margin-top:40px;border-left:5px solid var(--acc)"><h3>Official guidance</h3><p>Find your national regulator in the <a href="/regulators/">regulators directory</a> and free standards and guides in <a href="/resources/">resources</a>.</p></div></div></section>"""
        page(f"/topics/{slug}/",f"{title}: guidance, toolbox talks and tools | The EHS community",intro,body,"/topics/")

def regulators():
    regs=[]
    for r in REGULATORS:
        if r[0] not in regs: regs.append(r[0])
    chips='<button class="chip" type="button" data-f="All" aria-pressed="true">All</button>'+"".join(f'<button class="chip" type="button" data-f="{e(x)}" aria-pressed="false">{e(x)}</button>' for x in regs)
    rows="".join(f'<a class="card rg-item" data-cat="{e(rg)}" href="{u}" target="_blank" rel="noopener"><span class="tag">{e(c)}</span><h3>{e(b)}</h3><p>{e(n)}</p><p class="mut" style="margin-top:8px">{e(u.split("//")[1].rstrip("/"))} ↗</p></a>' for rg,c,b,u,n in REGULATORS)
    body=f"""
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Regulators</div><h1>Safety and environment regulators worldwide</h1><p class="lead">Official sources for law and guidance in {len(set(r[1] for r in REGULATORS))} countries and international bodies. Always work from the regulator's current text.</p></div></section>
<section class="band"><div class="wrap" data-filter=".rg-item"><div class="row" style="margin-bottom:16px"><input class="search" type="search" placeholder="Search by country or body" aria-label="Search regulators"></div>
<div class="chips">{chips}</div><div class="grid">{rows}</div><p class="none card" hidden>No match.</p>
<div class="card" style="margin-top:28px;border-left:5px solid var(--acc)"><h3>Missing your country?</h3><p><a href="{DISC}/categories/ideas">Suggest a regulator</a> and we'll add it.</p></div></div></section>"""
    page("/regulators/","OSH and environmental regulators worldwide | The EHS community","Directory of official health, safety and environment regulators in India, the GCC, the UK, EU, US, Canada, Australia and more.",body)

def templates():
    cards="".join(f'<a class="card" href="/templates/{t[0]}/">{ico("doc")}<h3>{e(t[1])}</h3><p>{e(t[2])}</p><span class="more">Open and print →</span></a>' for t in TEMPLATES)
    body=f"""
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Templates</div><h1>Free forms and templates</h1><p class="lead">Fill in on screen and print or save as PDF. Free to use and adapt for your site.</p></div></section>
<section class="band"><div class="wrap"><div class="grid">{cards}</div></div></section>"""
    page("/templates/","Free HSE templates: risk assessment, JSA, inspection checklist | The EHS community","Free printable risk assessment, job safety analysis, toolbox talk register, inspection checklist, incident report and hot work checklist.",body,"/templates/")
    for slug,title,intro,cols,n,fields in TEMPLATES:
        head="".join(f"<th>{e(c)}</th>" for c in cols)
        if slug=="site-inspection-checklist": rws=[[x]+[""]*(len(cols)-1) for x in INSPECTION]
        elif slug=="incident-report": rws=[[x,""] for x in INCIDENT]
        elif slug=="hot-work-permit-checklist": rws=[[x]+[""]*(len(cols)-1) for x in HOTWORK]
        else: rws=[[str(i+1) if cols[0] in ("No.","Step") else ""]+[""]*(len(cols)-1) for i in range(n)]
        body_rows="".join("<tr>"+"".join(f'<td contenteditable="true">{e(c)}</td>' for c in r)+"</tr>" for r in rws)
        hf="".join(f'<div><label>{e(f)}</label><div class="fill" contenteditable="true"></div></div>' for f in fields)
        body=f"""
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/templates/">Templates</a></div><h1>{e(title)}</h1><p class="lead">{e(intro)}</p>
<div class="row" style="margin-top:18px"><button class="btn p" type="button" data-print>Print or save as PDF</button></div></div></section>
<section class="band"><div class="wrap form-doc"><div class="doc-head"><strong>{e(title)}</strong><span>theehs.com</span></div>
<div class="fields">{hf}</div><div class="scroll"><table class="tpl"><thead><tr>{head}</tr></thead><tbody>{body_rows}</tbody></table></div>
<div class="fields" style="margin-top:18px"><div><label>Signed</label><div class="fill" contenteditable="true"></div></div><div><label>Date</label><div class="fill" contenteditable="true"></div></div></div>
<p class="mut no-print" style="margin-top:16px">Click any box to type. Nothing is saved or sent. Adapt this template to your procedures and the law where you work.</p></div></section>"""
        page(f"/templates/{slug}/",f"{title}: free template | The EHS community",intro,body,"/templates/")

def calendar():
    import calendar as cal
    rows="".join(f'<div class="card row" style="flex-wrap:nowrap;align-items:flex-start"><div class="dbox">{d}<small>{cal.month_abbr[m]}</small></div><div><h3>{e(n)}</h3><p>{e(x)}</p></div></div>' for m,d,n,x in sorted(CALENDAR))
    body=f"""
<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Safety calendar</div><h1>Safety and sustainability calendar</h1><p class="lead">Key awareness days and seasonal rules to plan campaigns and toolbox talks around.</p></div></section>
<section class="band"><div class="wrap"><div class="grid">{rows}</div></div></section>"""
    page("/calendar/","Safety and sustainability calendar | The EHS community","Key dates for safety and sustainability campaigns: National Safety Day, World Day for Safety and Health at Work, World Environment Day and more.",body)

def search_page():
    idx=[{"t":"Community Q&A","u":"/community/","d":"Ask and answer questions"},{"t":"Calculators","u":"/calculators/","d":"Incident rates, noise, TWA, carbon, risk matrix, NIOSH lifting, heat index, fall clearance, ladder"},
         {"t":"Regulators worldwide","u":"/regulators/","d":"Official regulators by country"},{"t":"Safety calendar","u":"/calendar/","d":"Key awareness days"},{"t":"Exams and qualifications","u":"/exams/","d":"BCSP NEBOSH IOSH CIH ISO GRI IEMA"}]
    idx+=[{"t":a["title"],"u":f'/articles/{a["slug"]}/',"d":a["desc"],"k":"Article"} for a in ARTICLES]
    idx+=[{"t":q["q"],"u":f'/community/q/{q["slug"]}/',"d":q["detail"],"k":"Q&A"} for q in QUESTIONS]
    idx+=[{"t":"Toolbox talk: "+t[1],"u":f"/toolbox-talks/{t[0]}/","d":t[3]+" "+" ".join(t[4]),"k":"Toolbox talk"} for t in TALKS]
    idx+=[{"t":h[1],"u":f"/topics/{h[0]}/","d":h[2],"k":"Topic"} for h in HUBS]
    idx+=[{"t":t[1],"u":f"/templates/{t[0]}/","d":t[2],"k":"Template"} for t in TEMPLATES]
    idx+=[{"t":g,"u":"/glossary/","d":d,"k":"Glossary"} for g,d in GLOSSARY]
    idx+=[{"t":r[1],"u":r[4],"d":r[2]+" "+r[3],"k":"Resource"} for r in RESOURCES]
    idx+=[{"t":f"{r[2]} ({r[1]})","u":r[3],"d":r[4],"k":"Regulator"} for r in REGULATORS]
    with open(os.path.join(OUT,"assets","search.json"),"w") as f: json.dump(idx,f)
    body=f"""
<section class="phead"><div class="wrap"><h1>Search</h1><form action="/search/" class="row" style="margin-top:16px"><input class="search" id="sq" type="search" name="q" placeholder="Search the site" aria-label="Search the site" style="background:#fff;color:#16201b"><button class="btn p" type="submit">Search</button></form></div></section>
<section class="band"><div class="wrap"><p class="mut" id="scount"></p><div class="list" id="sres" style="display:grid;gap:12px"></div>
<div class="card" id="sask" hidden style="margin-top:20px;border-left:5px solid var(--acc)"><h3>Didn't find it?</h3><p><a href="{NEWQ}">Ask the community</a>.</p></div></div></section>"""
    page("/search/","Search | The EHS community","Search articles, toolbox talks, templates, calculators, glossary and resources.",body)

home(); community(); articles(); resources(); calculators(); exams(); about(); notfound(); toolbox(); glossary(); hubs(); regulators(); templates(); calendar(); search_page()
urls = ["/topics/", "/templates/", "/regulators/", "/calendar/"] + [f"/topics/{h[0]}/" for h in HUBS] + [f"/templates/{t[0]}/" for t in TEMPLATES] + ["/", "/community/", "/articles/", "/toolbox-talks/", "/resources/", "/calculators/", "/exams/", "/glossary/", "/about/"] + [f"/toolbox-talks/{t[0]}/" for t in TALKS] + [f'/articles/{a["slug"]}/' for a in ARTICLES] + [f'/community/q/{q["slug"]}/' for q in QUESTIONS]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f: f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
with open(os.path.join(OUT, "CNAME"), "w") as f: f.write("theehs.com\n")
open(os.path.join(OUT, ".nojekyll"), "w").close()
with open(os.path.join(OUT, "assets", "favicon.svg"), "w") as f: f.write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
print("built", len(urls), "pages")
