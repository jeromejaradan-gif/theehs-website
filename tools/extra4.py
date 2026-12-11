"""Fourth wave: career-guidance articles for students in Kerala and India."""
FINDER = "https://ezdaninstituteoftechnology.blogspot.com/2026/12/find-my-course-free-1-minute-career.html"
LADDER = "https://ezdaninstituteoftechnology.blogspot.com/p/safety-career-ladder.html"
GUIDE = "https://ezdaninstituteoftechnology.blogspot.com/2026/12/course-ready-reckoner-which-ezdan.html"

def _partner(extra):
    return f'''
<div class="card" style="border-left:5px solid var(--acc);margin-top:28px">
<h3>Training in Kollam</h3>
<p>{extra}</p>
<p style="font-size:.9em;color:var(--mute,#666)">Disclosure: The EHS community works with Ezdan Institute of Technology, Kollam, on course guidance. Always compare more than one provider before you pay.</p>
</div>'''

ARTICLES4 = [
 dict(slug="become-a-safety-officer-in-kerala", title="How to become a safety officer in Kerala after Plus Two or a degree",
  topic="Careers & certifications", mins=6,
  desc="A realistic, step-by-step route from school or college to a safety officer job in India or the Gulf: diploma, first site job, NEBOSH IGC, Level 6 and chartered status.",
  body=f'''
<p>Every year thousands of students in Kerala ask the same question: <em>how do I become a safety officer?</em> The honest answer is that nobody walks straight from school into a safety officer job. It is a career you build in steps, and each step opens the next.</p>
<h2>Step 1: a practical diploma</h2>
<p>A Health, Safety &amp; Environment (HSE) or Fire &amp; Safety diploma teaches the basics: hazard identification, risk assessment, permit to work, working at height, lifting, PPE, fire prevention and emergency response. Choose one with real practical work, not only classroom theory.</p>
<h2>Step 2: your first site job</h2>
<p>Typical first roles are safety steward, safety assistant or fire watch on construction, industrial or facility sites. This is where you learn how work is really done. Employers value one or two years of genuine site experience more than any extra certificate.</p>
<h2>Step 3: an international certificate</h2>
<p>The NEBOSH International General Certificate (IGC) is often listed in Gulf job adverts. IOSH courses are useful short additions. These come from the awarding bodies through approved centres, so check the centre's approval before enrolling.</p>
<h2>Step 4: a Level 6 diploma and experience</h2>
<p>With a few years on site, a Level 6 diploma (for example the NEBOSH International Diploma or an OTHM Level 6) supports safety officer, safety engineer and advisor roles.</p>
<h2>Step 5: chartered or certified status</h2>
<p>For manager and senior roles, professionals work towards Chartered Membership of IOSH (CMIOSH) or the BCSP's CSP, both of which require qualifications plus documented experience.</p>
<h2>Who can start?</h2>
<ul>
<li>SSLC and Plus Two students who want an early start</li>
<li>ITI and polytechnic diploma holders</li>
<li>Graduates in any subject, including engineers moving into HSE</li>
<li>People already working on site who want a recognised qualification</li>
</ul>
<h2>Red flags</h2>
<ul>
<li>Any course that promises a job, a salary figure or a visa</li>
<li>A provider that can't tell you who awards the certificate</li>
<li>No practical training at all</li>
</ul>
<p>Ask instead what placement assistance is offered and what you will practise hands-on.</p>
''' + _partner(f'Ezdan Institute of Technology in Kollam runs HSE and Fire &amp; Safety diplomas for step 1. Their <a href="{LADDER}">safety qualification ladder</a> shows every level, and a free <a href="{FINDER}">1-minute course finder</a> suggests a starting point.')),

 dict(slug="choosing-a-fire-and-safety-course-kerala", title="Choosing a fire and safety course in Kerala: four checks before you pay",
  topic="Careers & certifications", mins=5,
  desc="Fire & Safety or HSE? Institute diploma or NEBOSH? Four questions to ask any training provider in Kollam or anywhere in Kerala before you enrol.",
  body=f'''
<p>Search for a fire and safety course in Kerala and you'll find dozens of institutes. Many are good; some are not. The "best" course depends on where you are starting and where you want to go, and four simple checks will protect your money and your time.</p>
<h2>First, pick the right type of course</h2>
<ul>
<li><strong>Fire &amp; Safety diploma:</strong> goes deep on fire prevention, extinguishers, fixed systems, fire fighting, evacuation and inspections. Suits fire watch and emergency response roles.</li>
<li><strong>HSE diploma:</strong> covers the wider safety job: risk assessment, permits, work at height, lifting, excavation, electrical safety and environmental control. Suits safety steward and supervisor roles.</li>
<li><strong>International certificate (NEBOSH IGC, IOSH):</strong> the usual next step, and often asked for in the Gulf.</li>
</ul>
<h2>Check 1: is it practical?</h2>
<p>Ask what you will physically do: extinguisher drills, permit exercises, scaffold and harness checks, mock inspections. A course that is all slides won't prepare you for a site.</p>
<h2>Check 2: who teaches it?</h2>
<p>Ask about the trainers' own site experience. People who have run permits and investigated incidents teach very differently from people who have only read about them.</p>
<h2>Check 3: what placement help is there?</h2>
<p>Placement assistance (CV help, interview practice, employer contacts) is valuable. A guaranteed job, salary or visa is a warning sign.</p>
<h2>Check 4: who awards the certificate?</h2>
<p>An institute's own diploma and an international certificate are both useful, but they are not the same thing. Know which one you are paying for, and check that any NEBOSH or IOSH centre is approved by that body.</p>
<h2>Then plan the next step</h2>
<p>A diploma gets you your first job. Experience plus NEBOSH IGC, and later a Level 6 diploma, builds the career. See our guide on <a href="/articles/become-a-safety-officer-in-kerala/">how to become a safety officer in Kerala</a>.</p>
''' + _partner(f'Ezdan Institute of Technology, near SBI Bank, Moonamkutty, Kollam, offers both a Fire &amp; Safety diploma and an HSE diploma. Not sure which fits you? Try their free <a href="{FINDER}">1-minute course finder</a>.')),

 dict(slug="mep-or-qa-qc-for-gulf-jobs", title="MEP or QA/QC: which suits an engineer heading for Gulf projects?",
  topic="Careers & certifications", mins=5,
  desc="Both MEP and QA/QC are in steady demand on Gulf construction and oil and gas projects. Here's how to choose based on the kind of work you enjoy.",
  body=f'''
<p>Mechanical, electrical and civil engineers in India often ask whether to specialise in MEP or in QA/QC before applying for Gulf jobs. Both are in steady demand on construction, facilities and oil and gas projects. The better choice depends on the work you actually enjoy.</p>
<h2>MEP: design and installation</h2>
<p>MEP (mechanical, electrical, plumbing) covers the systems that make a building work: HVAC, power and lighting, water supply, drainage and fire-fighting. MEP engineers size systems, read and prepare drawings, coordinate trades and supervise installation.</p>
<p><strong>Typical roles:</strong> MEP site engineer, HVAC engineer, electrical site or design engineer, MEP coordinator, facility management engineer.</p>
<h2>QA/QC: inspection and testing</h2>
<p>QA/QC engineers check that work meets drawings, specifications and codes. They inspect materials, witness tests, review documents and sign off work. In mechanical work, non-destructive testing (NDT) and welding inspection are core skills.</p>
<p><strong>Typical roles:</strong> QA/QC engineer or inspector, NDT technician, testing and commissioning engineer, and later welding or piping inspector or third-party inspector.</p>
<h2>A simple test</h2>
<p>Picture yourself installing a chiller plant. Now picture yourself checking a weld against a code. Whichever you'd rather do at 7 a.m. on a hot site is probably your answer.</p>
<h2>Other options</h2>
<ul>
<li><strong>Civil engineers</strong> who like costing and contracts can consider quantity surveying.</li>
<li><strong>Any engineer</strong> can move into HSE. Safety knowledge also strengthens both MEP and QA/QC careers, because every permit, test and commissioning activity has safety controls built in.</li>
</ul>
<h2>Whichever you choose</h2>
<p>Learn the relevant codes, keep a record of real projects you have worked on, and add recognised certifications as your experience grows. Be wary of any course that promises a Gulf job or salary.</p>
''' + _partner(f'Ezdan Institute of Technology in Kollam teaches MEP, Electrical System Designing, Mechanical, Civil and Electrical QA/QC, and Oil &amp; Gas courses. Their <a href="{GUIDE}">course guide</a> compares all 12 programmes side by side.')),
]
