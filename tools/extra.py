"""Extra content for theehs.com: toolbox talks, glossary and additional articles."""

# (slug, title, category, why it matters, key points, ask the crew)
TALKS = [
 ("work-at-height", "Work at height", "Construction",
  "Falls from height are one of the leading causes of fatal injuries at work worldwide, on construction sites and in maintenance alike.",
  ["Avoid work at height where you can: assemble at ground level, use extendable tools.",
   "Use collective protection first: guardrails, toe boards, scaffolds and mobile elevating work platforms.",
   "Inspect harnesses and lanyards before every use. Look for cuts, burns, stitching damage and deployed shock absorbers.",
   "Anchor only to points that are rated and approved for fall arrest. Never to pipes, conduit or handrails unless certified.",
   "Check there is enough clearance below for a fall arrest system to work before you rely on it.",
   "Cover or protect openings and mark them clearly. Never remove a cover without permission.",
   "Have a rescue plan before work starts. Suspension trauma can become serious within minutes."],
  ["Where on today's job could someone fall?", "What is our rescue plan if someone is suspended in a harness?", "When did you last inspect your harness, and what did you look for?"]),
 ("hot-work", "Hot work and fire prevention", "Fire safety",
  "Welding, cutting and grinding throw sparks that can travel many metres and smoulder unseen before a fire breaks out.",
  ["No hot work without a valid permit and a fire watch where required.",
   "Remove or protect combustibles around the work area. Cover gaps in floors and walls where sparks can fall through.",
   "Keep a suitable, charged extinguisher within reach and know how to use it.",
   "Check for flammable atmospheres with a calibrated gas detector before starting in tanks, drains or near fuel.",
   "Inspect hoses, regulators and flashback arrestors on gas cutting sets.",
   "Keep the fire watch for the time the permit requires after work stops. Smouldering fires start late.",
   "Report any damaged equipment and take it out of use."],
  ["What combustibles are near today's hot work?", "Who is the fire watch, and how long do they stay after we finish?", "Where is the nearest extinguisher and alarm point?"]),
 ("confined-space", "Confined space entry", "Process safety",
  "Many confined space deaths involve would-be rescuers who enter without breathing protection to help a collapsed colleague.",
  ["Never enter a confined space without a permit, a trained attendant and a rescue plan.",
   "Isolate and lock out all energy and process lines before entry.",
   "Test the atmosphere for oxygen, flammable gases and toxic gases before entry and keep monitoring during work.",
   "Ventilate the space and keep ventilation running.",
   "The attendant stays outside, keeps contact with entrants and never enters to rescue.",
   "Use rescue equipment such as a tripod and winch where vertical retrieval may be needed.",
   "If an alarm sounds or anyone feels unwell, everyone leaves immediately."],
  ["What hazards could be inside this space today?", "What gas readings must we see before entry?", "If someone collapses inside, what exactly do we do?"]),
 ("manual-handling", "Manual handling", "Health",
  "Musculoskeletal injuries from lifting, carrying and repetitive work are among the most common causes of lost time.",
  ["Ask first: can the load be moved mechanically, split or delivered closer?",
   "Check the load's weight, size and grip before lifting. Test by rocking it.",
   "Plan the route. Clear obstructions and know where the load will be put down.",
   "Keep the load close to the waist, bend the knees and avoid twisting.",
   "Use team lifts for heavy or awkward items, with one person giving instructions.",
   "Take breaks for repetitive tasks and rotate jobs where possible.",
   "Report pain early. Early treatment prevents long-term injury."],
  ["Which loads today could be moved with equipment instead?", "What makes this load awkward to handle?", "Who coordinates team lifts?"]),
 ("heat-stress", "Heat stress", "Health",
  "Heat exhaustion can progress to heatstroke, a medical emergency that can kill. Outdoor workers in hot climates are at highest risk.",
  ["Drink water regularly, before you feel thirsty. Small amounts often.",
   "Use shaded or cooled rest areas during breaks.",
   "Follow the local midday work restrictions and the site's work-rest schedule.",
   "New and returning workers need time to acclimatise. Build up exposure over several days.",
   "Know the signs: heavy sweating, dizziness, headache, nausea, confusion, hot dry skin.",
   "If someone shows heatstroke signs, call for medical help, move them to shade and cool them immediately.",
   "Watch your colleagues. People with heat illness may not notice their own symptoms."],
  ["What are the signs of heat exhaustion and heatstroke?", "Where are our shaded rest areas and water points?", "Who is new to the site and still acclimatising?"]),
 ("electrical-safety", "Electrical safety", "Construction",
  "Contact with live electricity causes burns, cardiac arrest and falls. Many electrical incidents happen during maintenance and retrofit work.",
  ["Treat every conductor as live until it is proven dead by a competent person.",
   "Isolate, lock out, tag out and test before work. Re-test after any break.",
   "Inspect portable tools, cables and plugs before use. Remove damaged equipment from use.",
   "Use earth leakage protection (RCD or ELCB) on portable equipment and test it regularly.",
   "Keep cables off the floor and away from water, sharp edges and vehicle routes.",
   "Locate buried and hidden services before drilling or excavating.",
   "Only authorised electricians work on electrical installations."],
  ["How do we prove a circuit is dead before work?", "When was the RCD on this board last tested?", "Where could there be hidden cables in today's work area?"]),
 ("excavation", "Excavation safety", "Construction",
  "Trench collapses can bury workers in seconds. Excavations also expose buried services and create fall hazards.",
  ["Locate and mark underground services before digging. Use cable locators and trial holes.",
   "Support, shore or batter back the sides of excavations according to the design.",
   "Keep spoil, materials and vehicles away from the edge.",
   "Provide safe access and egress, such as a ladder within a short distance of every worker.",
   "Barricade excavations and cover or fence them when unattended.",
   "Inspect excavations at the start of each shift and after rain or any event that may affect stability.",
   "Test the atmosphere in deep excavations where gases may collect."],
  ["Which services run near today's excavation?", "How is the excavation supported?", "When was it last inspected, and by whom?"]),
 ("lifting-operations", "Lifting operations", "Construction",
  "Dropped loads and crane overturns cause some of the most serious incidents on site.",
  ["Every lift needs a lift plan, and critical lifts need a detailed one approved in advance.",
   "Use only certified lifting equipment with current inspection records.",
   "Check slings, shackles and hooks before use. Remove damaged gear.",
   "Know the load weight and the crane's capacity at the radius needed.",
   "Keep people out from under suspended loads. Use tag lines to control the load.",
   "Use one signaller, agreed signals or radio, and stop when communication is lost.",
   "Check ground conditions and outrigger support before setting up."],
  ["What is the load weight and the crane's capacity at this radius?", "Who is the signaller, and how will we communicate?", "Where is the exclusion zone?"]),
 ("ppe", "Personal protective equipment", "General",
  "PPE is the last line of defence. It only works if it is the right type, fits, is in good condition and is worn correctly.",
  ["PPE comes after elimination, substitution, engineering and administrative controls, not instead of them.",
   "Wear the PPE the task's risk assessment requires, every time.",
   "Check fit: respirators need a face-fit test, and gloves and boots must be the right size.",
   "Inspect PPE before use and replace anything damaged or expired.",
   "Store PPE clean and dry, away from sunlight and chemicals.",
   "Know the limits: a dust mask does not protect against gases or vapours.",
   "Ask if the PPE you have doesn't suit the job."],
  ["What PPE does today's task need, and why?", "When were respirators last fit tested?", "Is anyone's PPE damaged or uncomfortable?"]),
 ("housekeeping", "Housekeeping and slips, trips and falls", "General",
  "Slips and trips on the same level are among the most common causes of workplace injury, and poor housekeeping also feeds fires.",
  ["Keep walkways, stairs and emergency exits clear at all times.",
   "Clean up spills immediately or mark them until they can be cleaned.",
   "Route cables and hoses overhead or along edges, or cover them.",
   "Store materials neatly and stack them stably.",
   "Remove waste regularly and segregate it for recycling.",
   "Make sure lighting is adequate, especially on stairs and at night.",
   "Report damaged flooring, steps and handrails."],
  ["What trip hazards are on our walkways right now?", "Where does waste go, and how often is it cleared?", "Are all emergency exits clear?"]),
]

GLOSSARY = [
 ("ALARP","As low as reasonably practicable: risk reduced until the cost of further reduction is grossly disproportionate to the benefit."),
 ("BBS","Behaviour-based safety: programmes that observe and give feedback on safe and unsafe behaviours."),
 ("BRSR","Business Responsibility and Sustainability Report: SEBI's ESG disclosure format for listed companies in India."),
 ("Bow-tie analysis","A diagram showing threats leading to a top event, its consequences, and the barriers on each side."),
 ("Carbon footprint","Total greenhouse gas emissions caused by an organisation, product or activity, in tonnes of CO₂ equivalent."),
 ("CAPA","Corrective and preventive action: actions to fix the causes of a problem and stop it happening elsewhere."),
 ("COSHH","Control of Substances Hazardous to Health: the UK regulations, and the general practice of assessing chemical exposure."),
 ("CSRD","Corporate Sustainability Reporting Directive: the EU law requiring detailed sustainability reporting."),
 ("DART rate","Days away, restricted or transferred: cases per 200,000 hours worked."),
 ("dB(A)","A-weighted decibel: a sound level adjusted to how the human ear responds."),
 ("Exchange rate (noise)","The increase in sound level that halves the permitted exposure time: 5 dB for OSHA, 3 dB for NIOSH."),
 ("ESG","Environmental, social and governance: the three pillars investors use to judge sustainability performance."),
 ("FMEA","Failure mode and effects analysis: a structured review of how each part of a system could fail and what happens."),
 ("GHG Protocol","The global standard for measuring and reporting greenhouse gas emissions in Scopes 1, 2 and 3."),
 ("GRI 403","The GRI Standard for reporting occupational health and safety."),
 ("HAZID","Hazard identification study: an early, structured workshop to identify major hazards."),
 ("HAZOP","Hazard and operability study: a systematic review of a process design using guidewords such as more, less and no."),
 ("Hierarchy of controls","Elimination, substitution, engineering controls, administrative controls and PPE, in order of effectiveness."),
 ("HIRA","Hazard identification and risk assessment."),
 ("HOP","Human and organisational performance: an approach that treats error as normal and focuses on improving systems."),
 ("IDLH","Immediately dangerous to life or health: a concentration that could cause death or permanent harm or prevent escape."),
 ("Incident investigation","A structured process to find the immediate, underlying and root causes of an event."),
 ("ISO 14001","The international standard for environmental management systems."),
 ("ISO 45001","The international standard for occupational health and safety management systems."),
 ("ISO 45003","Guidance on managing psychosocial risk within an ISO 45001 system."),
 ("JSA / JHA","Job safety analysis or job hazard analysis: breaking a task into steps and identifying hazards and controls for each."),
 ("Just culture","A culture that distinguishes honest error from reckless behaviour, so people report problems without fear."),
 ("Lagging indicator","A measure of harm that has already occurred, such as injury rates."),
 ("Leading indicator","A measure of activities and conditions that prevent harm, such as inspections completed."),
 ("LEL","Lower explosive limit: the lowest concentration of a gas in air that can ignite."),
 ("LOTO","Lockout/tagout: isolating energy sources and securing them with locks and tags before work."),
 ("LTI","Lost-time injury: an injury that keeps a worker away from work beyond the day of the incident."),
 ("LTIFR","Lost-time injury frequency rate: LTIs per 1,000,000 hours worked (some use 200,000)."),
 ("MOC","Management of change: a process to assess the risk of changes to plant, process, people or procedures."),
 ("Near miss","An event that could have caused harm but did not."),
 ("OEL","Occupational exposure limit: the maximum airborne concentration of a substance workers may be exposed to."),
 ("PEL","Permissible exposure limit: OSHA's legally enforceable exposure limits in the US."),
 ("PSM","Process safety management: managing hazards from highly hazardous chemicals; also OSHA 29 CFR 1910.119."),
 ("PTW","Permit to work: a formal written system to control high-risk work."),
 ("REL","Recommended exposure limit: NIOSH's recommended limits in the US."),
 ("Risk","The combination of the likelihood of harm and its severity."),
 ("Root cause","The underlying system failure that, if fixed, prevents recurrence."),
 ("Safety culture","Shared values, beliefs and behaviours that determine how safety is managed."),
 ("Scope 1, 2, 3","Direct emissions; indirect emissions from purchased energy; all other value-chain emissions."),
 ("SDS","Safety data sheet: the supplier's document describing a chemical's hazards and safe handling."),
 ("SIF","Serious injury and fatality: events with potential for life-altering or fatal outcomes."),
 ("STEL","Short-term exposure limit: a 15-minute time-weighted average exposure limit."),
 ("Swiss cheese model","James Reason's model showing incidents occur when holes in several defensive layers line up."),
 ("TRIR","Total recordable incident rate: recordable cases per 200,000 hours worked."),
 ("TWA","Time-weighted average: average exposure over a period, usually 8 hours."),
 ("WBGT","Wet bulb globe temperature: a heat stress index combining temperature, humidity, radiant heat and wind."),
]

MORE_ARTICLES = [
 dict(slug="permit-to-work-that-works", title="Permit-to-work systems that actually work", topic="Safety", mins=6,
  desc="Why permits fail in practice, and the design and field checks that turn paperwork into real control of high-risk work.",
  body='''
<p>Permit-to-work (PTW) systems control the highest-risk work on site: hot work, confined spaces, work at height, electrical isolation, excavation and lifting. Many serious incidents investigated worldwide involved a permit that existed on paper but failed in the field.</p>
<h2>Why permits fail</h2>
<ul>
<li><strong>Signed without seeing.</strong> Issuers approve permits from the office without visiting the job.</li>
<li><strong>Vague scope.</strong> "Maintenance work, Area 3" allows almost anything.</li>
<li><strong>Isolations not verified.</strong> The lock is on, but nobody tested that the equipment is actually dead.</li>
<li><strong>Conflicting work.</strong> Two permits in the same area create a hazard neither one considers, such as hot work beside a tank being opened.</li>
<li><strong>Handover gaps.</strong> The shift changes and nobody briefs the new crew on the permit conditions.</li>
</ul>
<h2>Design features that make a difference</h2>
<table><thead><tr><th>Feature</th><th>What good looks like</th></tr></thead><tbody>
<tr><td>Defined roles</td><td>Named, trained and authorised issuers, receivers and isolating authorities</td></tr>
<tr><td>Specific scope</td><td>Exact location, equipment tag, task and time window</td></tr>
<tr><td>Linked documents</td><td>Risk assessment, method statement, isolation certificate and gas test results attached</td></tr>
<tr><td>Joint site visit</td><td>Issuer and receiver walk the job together before signing</td></tr>
<tr><td>Permit board</td><td>A live display of all active permits, isolations and conflicting work</td></tr>
<tr><td>Formal close-out</td><td>The area is checked and handed back before isolations are removed</td></tr>
</tbody></table>
<h2>A five-minute field check</h2>
<ol>
<li>Is the permit displayed at the job, and is it the right one for this task?</li>
<li>Do the people doing the work know the permit conditions?</li>
<li>Are the isolations in place, locked and verified?</li>
<li>Are the gas test results current, if required?</li>
<li>Are the controls on the permit actually in place, such as the fire watch, barricades or the rescue kit?</li>
</ol>
<blockquote>A permit is a conversation about risk that happens to be written down. If the conversation didn't happen, the paper won't save anyone.</blockquote>
<p>Use the <a href="/toolbox-talks/">toolbox talk library</a> to brief crews on hot work, confined spaces and electrical safety before permitted work starts.</p>'''),
 dict(slug="heat-stress-gcc-india", title="Heat stress at work: protecting outdoor workers in the GCC and India", topic="Health & hygiene", mins=7,
  desc="The GCC's 2026 midday work restrictions, the signs of heat illness, and a practical heat stress plan for sites in hot climates.",
  body='''
<p>Heat illness is preventable, yet every summer workers in hot climates collapse from heat exhaustion and heatstroke. Construction, logistics, oil and gas and agriculture carry the highest risk.</p>
<h2>GCC midday work restrictions (2026)</h2>
<table><thead><tr><th>Country</th><th>Period</th><th>Restricted hours</th></tr></thead><tbody>
<tr><td>UAE</td><td>15 June – 15 September</td><td>12:30 – 15:00 (outdoor work in direct sun)</td></tr>
<tr><td>Saudi Arabia</td><td>15 June – 15 September</td><td>12:00 – 15:00 (outdoor work in direct sun)</td></tr>
<tr><td>Qatar</td><td>1 June – 15 September</td><td>10:00 – 15:30 (Ministerial Decision No. 17 of 2021)</td></tr>
<tr><td>Kuwait</td><td>1 June – 31 August</td><td>11:00 – 16:00</td></tr>
</tbody></table>
<p>These rules are announced each year, and exemptions exist for work that cannot be stopped for technical reasons. Qatar also applies a heat-stress limit based on WBGT that can stop work outside the fixed hours. Always check the current year's announcement from the labour ministry.</p>
<h2>Know the signs</h2>
<table><thead><tr><th>Condition</th><th>Signs</th><th>Action</th></tr></thead><tbody>
<tr><td>Heat exhaustion</td><td>Heavy sweating, weakness, dizziness, headache, nausea, cramps</td><td>Move to shade or a cool room, give water, loosen clothing, monitor. Get medical help if no improvement.</td></tr>
<tr><td>Heatstroke</td><td>Confusion, slurred speech, collapse, seizures, hot skin (dry or sweating)</td><td><strong>Emergency.</strong> Call for medical help, move to shade and cool rapidly with water, ice packs and fanning.</td></tr>
</tbody></table>
<h2>A practical heat stress plan</h2>
<ul>
<li><strong>Measure the heat.</strong> Use WBGT, not just air temperature, and set work-rest cycles by WBGT and workload.</li>
<li><strong>Schedule around the heat.</strong> Start early, move heavy tasks to cooler hours and follow the midday restrictions.</li>
<li><strong>Acclimatise people.</strong> New and returning workers build up exposure gradually over the first week or two.</li>
<li><strong>Provide water, shade and cooling.</strong> Cool drinking water close to the work, shaded or air-conditioned rest areas, and cooling vests where useful.</li>
<li><strong>Use a buddy system.</strong> People with heat illness often don't recognise their own symptoms.</li>
<li><strong>Train everyone,</strong> in a language they understand, on the signs and first aid.</li>
<li><strong>Health checks.</strong> Some conditions and medicines raise risk. Occupational health should advise on fitness for hot work.</li>
</ul>
<h2>India</h2>
<p>India has no single national midday ban. State disaster management authorities issue heat action plans and heatwave advisories, and many employers adopt shifted hours in peak summer. Use the same WBGT-based plan, follow state advisories, and remember that humidity in coastal cities raises heat strain even at moderate temperatures.</p>
<p>Brief your crew with the <a href="/toolbox-talks/heat-stress/">heat stress toolbox talk</a>.</p>'''),
 dict(slug="how-to-prepare-for-the-csp-exam", title="How to prepare for the CSP exam: a practical study strategy", topic="Careers & certifications", mins=6,
  desc="A study approach for the BCSP Certified Safety Professional exam: using the blueprint, building a plan, practising questions and managing exam day.",
  body='''
<p>The Certified Safety Professional (CSP) is one of the most respected credentials in occupational safety. The exam covers a wide body of knowledge, from math and engineering controls to management systems, law and training. A structured plan matters more than the number of hours you put in.</p>
<h2>1. Start from the official blueprint</h2>
<p>BCSP publishes an exam blueprint listing each domain and its weighting. Download the current version from <a href="https://www.bcsp.org">bcsp.org</a> and treat it as your syllabus. Rate yourself honestly on each domain: strong, partial or weak.</p>
<h2>2. Build a realistic plan</h2>
<ul>
<li>Most working professionals plan for several months of steady study rather than a short cram.</li>
<li>Book study time in your calendar, for example four evenings a week plus a longer weekend session.</li>
<li>Spend the most time on heavily weighted domains where you are weakest.</li>
</ul>
<h2>3. Master the calculations</h2>
<p>Many candidates lose marks on math: incident rates, noise, ventilation, statistics, engineering economics and mechanics. Learn the formulas on the supplied reference sheet, and practise until you can solve problems quickly. Try the <a href="/calculators/">calculators</a> to check your working.</p>
<h2>4. Practise with exam-style questions</h2>
<ul>
<li>Do timed sets of questions, not just reading.</li>
<li>For every wrong answer, write down why the right answer is right. That's where learning happens.</li>
<li>Take full-length mock exams in the final weeks to build stamina and timing.</li>
</ul>
<h2>5. Study with others</h2>
<p>Study groups, mentors and structured courses keep you accountable and fill gaps faster. Ask questions in the <a href="/community/">community Q&amp;A</a>; explaining a concept to someone else is one of the best ways to learn it.</p>
<h2>6. Exam day</h2>
<ul>
<li>Check the testing centre rules, ID requirements and permitted calculator in advance.</li>
<li>Pace yourself: mark hard questions, move on and come back.</li>
<li>Read every option. Many questions ask for the <em>best</em> or <em>first</em> action.</li>
</ul>
<blockquote>The CSP rewards practitioners who understand why controls work, not people who memorise lists.</blockquote>
<p>Eligibility requirements change from time to time. Confirm the current rules for the CSP and the qualifying credentials on the BCSP website before you apply.</p>'''),
]
