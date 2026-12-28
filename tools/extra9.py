"""Ninth wave: lockout/tagout, H2S limits, TRIR/LTIFR, job hazard analysis and What is EHS articles (Dec 2026)."""

ARTICLES9 = [
 dict(slug='lockout-tagout-procedure', title='Lockout/tagout procedure: 8 steps and the mistakes that hurt people',
  topic='Safety', mins=5,
  desc='How to lock out a machine in 8 steps, the energy sources people miss, who may remove a lock, and what the OSHA lockout/tagout standard requires.',
  faq=[('What are the steps of lockout/tagout?',
  'Prepare, tell affected people, shut down, isolate every energy source, apply locks and tags, release stored energy, verify that the machine is '
  'dead, then do the work and restore it safely.'),
 ('What is the difference between lockout and tagout?',
  "Lockout uses a lock to hold an isolator in the safe position. Tagout uses only a warning tag, which doesn't physically stop anyone from operating "
  'it.'),
 ('Is an emergency stop button the same as lockout?',
  "No. An emergency stop halts the machine, but it doesn't isolate the energy or stop someone from resetting it."),
 ('How often must LOTO procedures be inspected?',
  'In US general industry, OSHA requires an inspection of each energy control procedure at least once a year.')],
  body='''
<p><strong>Lockout/tagout (LOTO) means isolating a machine from every energy source, locking it off, releasing any stored energy and proving it's dead before anyone works on it.</strong> The lock stops someone switching it back on. The tag says who is working and why.</p>
<p>It's one of the standards US OSHA cites most: third on its preliminary list for fiscal year 2026. The usual problems aren't exotic. A step gets skipped, or nobody checks.</p>
<h2>The LOTO procedure in 8 steps</h2>
<table>
<thead>
<tr>
<th>Step</th>
<th>What to do</th>
<th>Where it goes wrong</th>
</tr>
</thead>
<tbody>
<tr>
<td>1. Prepare</td>
<td>Identify every energy source and how to isolate each one</td>
<td>Relying on memory instead of the machine's written procedure</td>
</tr>
<tr>
<td>2. Tell people</td>
<td>Warn everyone affected that the machine is going off</td>
<td>The next shift isn't told</td>
</tr>
<tr>
<td>3. Shut down</td>
<td>Stop the machine in the normal way</td>
<td>Pulling the isolator while it's running</td>
</tr>
<tr>
<td>4. Isolate</td>
<td>Open the breakers, close the valves, block the moving parts</td>
<td>Missing a second supply</td>
</tr>
<tr>
<td>5. Lock and tag</td>
<td>Each person fits their own lock and tag</td>
<td>One lock "for the team"</td>
</tr>
<tr>
<td>6. Release stored energy</td>
<td>Bleed, drain, discharge, lower or block</td>
<td>Forgetting springs, pressure and gravity</td>
</tr>
<tr>
<td>7. <strong>Verify</strong></td>
<td>Try to start it, and test for voltage or pressure</td>
<td>Skipping it because "it's off"</td>
</tr>
<tr>
<td>8. Do the work, then restore</td>
<td>Clear tools and people, remove locks, tell everyone, restart</td>
<td>Starting up with a guard still off</td>
</tr>
</tbody>
</table>
<p><strong>Step 7 saves lives.</strong> Check that the area is clear, try the start button, then return the control to off. For electrical work, a competent person tests that the circuit is dead with a tester they've proved on a known live source, before and after.</p>
<h2>Don't stop at electricity: the energy sources to check</h2>
<table>
<thead>
<tr>
<th>Energy</th>
<th>Example</th>
<th>How to make it safe</th>
</tr>
</thead>
<tbody>
<tr>
<td>Electrical</td>
<td>Mains, back-up supply, solar, batteries</td>
<td>Isolate, lock, prove dead</td>
</tr>
<tr>
<td>Stored electrical</td>
<td>Capacitors, drives</td>
<td>Discharge, wait the time on the label, then test</td>
</tr>
<tr>
<td>Mechanical</td>
<td>Flywheels, springs</td>
<td>Wait for it to stop, then release or block</td>
</tr>
<tr>
<td>Hydraulic</td>
<td>Presses, lifts</td>
<td>Lower the load, bleed the pressure</td>
</tr>
<tr>
<td>Pneumatic</td>
<td>Cylinders, air lines</td>
<td>Close, vent, lock</td>
</tr>
<tr>
<td>Gravity</td>
<td>Raised platforms, vertical doors</td>
<td>Lower, pin or prop</td>
</tr>
<tr>
<td>Thermal</td>
<td>Steam, hot surfaces</td>
<td>Isolate, drain, let it cool</td>
</tr>
<tr>
<td>Chemical</td>
<td>Process lines, tanks</td>
<td>Isolate, drain, and blank or disconnect where needed</td>
</tr>
</tbody>
</table>
<p>Walk around the machine with the person who maintains it and count the sources. If your number is different from the written procedure, stop and correct the procedure.</p>
<h2>Lockout or tagout: is a tag enough?</h2>
<p>A tag is a warning. It can't hold a switch in the off position. OSHA's own standard describes tags as "essentially warning devices". Use a lock wherever the equipment can take one. If it can't, plan extra protection and fit a lockable isolator when you next have the chance.</p>
<p>Locks used for isolation should be:</p>
<ul>
<li>Used for nothing else, and easy to recognise by colour or shape</li>
<li>Marked with the name of the person who fitted them</li>
<li>Strong enough that they can't be removed without real force</li>
</ul>
<h2>Who removes the lock?</h2>
<p><strong>The person who fitted it.</strong> That's the rule that makes everyone trust the system.</p>
<p>People do go home with the key in their pocket, so plan for it. A safe procedure to remove someone else's lock should include:</p>
<ol>
<li>Checking that the person isn't on site</li>
<li>Trying to contact them</li>
<li>Inspecting the machine and confirming that nobody is at risk</li>
<li>Authorisation from a named manager, in writing</li>
<li>Telling the person before they start work again</li>
</ol>
<p>Never cut a lock because the line is waiting.</p>
<h2>Group work and shift changes</h2>
<p><strong>Group lockout.</strong> Isolate the machine, put the keys in a lock box, and have every worker put their own lock on the box. The machine can't restart until the last person takes their lock off. One named person coordinates.</p>
<p><strong>Shift change.</strong> The incoming person fits their lock before the outgoing person removes theirs, so the machine is never unprotected. Walk the isolation together.</p>
<p><strong>Contractors.</strong> Agree whose procedure applies before work starts, and exchange the details in writing.</p>
<h2>Six mistakes behind serious LOTO injuries</h2>
<ol>
<li><strong>Clearing a jam "quickly"</strong> without isolating. The jam holds energy, and the machine moves when it clears.</li>
<li><strong>Using the emergency stop as isolation.</strong> It stops the machine, but it doesn't isolate it.</li>
<li><strong>Isolating the wrong machine.</strong> Labels that don't match the drawings are a trap.</li>
<li><strong>Missing the second feed,</strong> such as a generator, a UPS or a neighbouring line.</li>
<li><strong>Assuming pressure has gone</strong> because the gauge reads zero. Gauges fail too.</li>
<li><strong>Leaving other trades out.</strong> Cleaners and operators need to know what a lock means.</li>
</ol>
<h2>What OSHA requires, in short</h2>
<p>US rule 29 CFR 1910.147 covers general industry. Construction and some other sectors have separate rules. The main duties are:</p>
<ul>
<li>A written energy control programme, with a procedure for each machine unless it meets every condition of a narrow exemption</li>
<li>Training for the people who lock out, the people who use the machines and anyone else in the area</li>
<li><strong>An inspection of each procedure at least once a year,</strong> done by an authorised person who isn't the one using it</li>
<li>Records of the training and the inspections</li>
</ul>
<p>Minor adjustments during normal production can be exempt, but only if they're routine, repetitive and part of production, and other effective protection is in place. Clearing a jam with the guard open rarely qualifies.</p>
<p><strong>Is the rule changing?</strong> OSHA planned to propose an update on computer-based controls in November 2026. We found no published proposal when we checked on 28 December 2026, so the current rule still applies.</p>
<p>Outside the US the legal wording differs, but the steps are the same. Check your national rules and any client standard.</p>
<h2>Quick check before you put your hands in</h2>
<ul>
<li>I know every energy source on this machine</li>
<li>Each one is isolated and locked</li>
<li><strong>My own</strong> lock is on, and the key is in my pocket</li>
<li>Stored energy has been released</li>
<li>I tried to start it, and it stayed off</li>
<li>Everyone nearby knows</li>
</ul>
<h2>Frequently asked questions</h2>
<h3>What are the steps of lockout/tagout?</h3>
<p>Prepare, tell affected people, shut down, isolate every energy source, apply locks and tags, release stored energy, verify that the machine is dead, then do the work and restore it safely.</p>
<h3>What is the difference between lockout and tagout?</h3>
<p>Lockout uses a lock to hold an isolator in the safe position. Tagout uses only a warning tag, which doesn't physically stop anyone from operating it.</p>
<h3>Is an emergency stop button the same as lockout?</h3>
<p>No. An emergency stop halts the machine, but it doesn't isolate the energy or stop someone from resetting it.</p>
<h3>How often must LOTO procedures be inspected?</h3>
<p>In US general industry, OSHA requires an inspection of each energy control procedure at least once a year.</p>
<h2>Next steps</h2>
<p>Working on electrical systems? Read <a href="/articles/electrical-testing-before-energising/">before you energise</a>. Isolation works best with a good permit, so see <a href="/articles/permit-to-work-that-works/">permit-to-work systems that work</a>, and brief your crew with the <a href="/toolbox-talks/electrical-safety/">electrical safety toolbox talk</a>. Got a machine that's hard to isolate? <a href="{DISC}">Ask the community</a>.</p>
<h2>Sources</h2>
<ul>
<li>OSHA, <a href="https://www.law.cornell.edu/cfr/text/29/1910.147">29 CFR 1910.147</a></li>
<li>OSHA, <a href="https://osha.gov/control-hazardous-energy">Control of hazardous energy</a></li>
<li>OSHA, <a href="https://www.osha.gov/top10citedstandards">Top 10 most frequently cited standards</a></li>
<li>FieldNews, <a href="https://fieldnews.net/news/osha-targets-november-proposal-to-revisit-computer-based-lot/">OSHA targets November proposal on computer-based lockout controls</a></li>
</ul>
'''),
 dict(slug='h2s-exposure-limits', title='H2S exposure limits: what each level does and when to get out',
  topic='Health & hygiene', mins=5,
  desc='OSHA, NIOSH, ACGIH and UK exposure limits for hydrogen sulfide side by side, the effects at each ppm level, alarm settings and what to do in a release.',
  faq=[('What is the safe limit for H2S?',
  'It depends on the country. The ACGIH guideline is 1 ppm over 8 hours, Great Britain uses 5 ppm over 8 hours, and US OSHA sets a 20 ppm ceiling '
  'for general industry and 10 ppm over 8 hours for construction.'),
 ('What level of H2S is fatal?',
  'At 500 to 700 ppm people can collapse within 5 minutes and die within an hour. At 700 to 1,000 ppm they can lose consciousness within one or two '
  'breaths.'),
 ('Can you smell H2S?', 'Yes at low levels, but at around 100 ppm you lose your sense of smell within minutes. Never use smell as a warning.'),
 ('Is H2S heavier than air?', 'Yes, slightly. It can collect in low places such as pits, trenches and tank bottoms.')],
  body='''
<p><strong>Hydrogen sulfide (H2S) is immediately dangerous to life or health at 100 ppm, and at 700 ppm or more one or two breaths can knock a person down.</strong> Workplace limits are far lower. They range from 1 ppm to 20 ppm, depending on who sets them.</p>
<p>This guide puts the limits side by side, explains what each level does to the body, and covers what to do when an alarm sounds.</p>
<h2>H2S exposure limits compared</h2>
<table>
<thead>
<tr>
<th>Source</th>
<th>Limit</th>
<th>Type</th>
</tr>
</thead>
<tbody>
<tr>
<td>ACGIH (guideline)</td>
<td><strong>1 ppm</strong></td>
<td>8-hour average</td>
</tr>
<tr>
<td>ACGIH (guideline)</td>
<td><strong>5 ppm</strong></td>
<td>Short-term (15 minutes)</td>
</tr>
<tr>
<td>Great Britain (HSE, EH40)</td>
<td><strong>5 ppm</strong></td>
<td>8-hour average</td>
</tr>
<tr>
<td>Great Britain (HSE, EH40)</td>
<td><strong>10 ppm</strong></td>
<td>Short-term (15 minutes)</td>
</tr>
<tr>
<td>NIOSH (US recommendation)</td>
<td><strong>10 ppm</strong></td>
<td>10-minute ceiling</td>
</tr>
<tr>
<td>OSHA, construction and shipyards</td>
<td><strong>10 ppm</strong></td>
<td>8-hour average</td>
</tr>
<tr>
<td>OSHA, general industry</td>
<td><strong>20 ppm</strong></td>
<td>Ceiling</td>
</tr>
<tr>
<td>OSHA, general industry</td>
<td><strong>50 ppm</strong></td>
<td>Peak, for one period of up to 10 minutes, if there's no other measurable exposure in the shift</td>
</tr>
<tr>
<td><strong>IDLH (NIOSH)</strong></td>
<td><strong>100 ppm</strong></td>
<td>Immediately dangerous to life or health</td>
</tr>
</tbody>
</table>
<p><strong>Which one should you use?</strong> The law where you work sets the minimum. In the Gulf and India, check the national rules and your client's standard, because many oil and gas clients set tighter limits. If two limits apply, work to the lower one.</p>
<h2>What H2S does at different levels</h2>
<table>
<thead>
<tr>
<th>Level (ppm)</th>
<th>Typical effects</th>
</tr>
</thead>
<tbody>
<tr>
<td>0.01 to 1.5</td>
<td>You can smell it, like rotten eggs</td>
</tr>
<tr>
<td>2 to 5</td>
<td>Nausea, watering eyes or headaches if it goes on for long</td>
</tr>
<tr>
<td>20</td>
<td>Tiredness, headache, dizziness, irritability</td>
</tr>
<tr>
<td>50 to 100</td>
<td>Sore eyes and airways after about an hour</td>
</tr>
<tr>
<td><strong>100</strong></td>
<td>Coughing, and <strong>loss of smell within 2 to 15 minutes</strong></td>
</tr>
<tr>
<td>200 to 300</td>
<td>Strong irritation, with a risk of fluid on the lungs</td>
</tr>
<tr>
<td><strong>500 to 700</strong></td>
<td>Collapse within 5 minutes, death within 30 to 60 minutes</td>
</tr>
<tr>
<td><strong>700 to 1,000</strong></td>
<td>Unconscious within one or two breaths, death within minutes</td>
</tr>
<tr>
<td>Over 1,000</td>
<td>Death almost at once</td>
</tr>
</tbody>
</table>
<p><em>Source: OSHA. People react differently, and some people with asthma are affected at low levels.</em></p>
<h2>Never trust your nose</h2>
<p>H2S smells strongest when it's least dangerous. Around 100 ppm it switches off your sense of smell. So when the smell fades, there are two explanations: the gas has gone, or there's now enough of it to kill you. <strong>Only a working gas monitor can tell you which.</strong></p>
<h2>Where you'll find it</h2>
<ul>
<li>Oil and gas wells, separators, tanks and sour gas lines</li>
<li>Refineries and petrochemical plants</li>
<li>Sewers, manholes, pumping stations and wastewater plants</li>
<li>Manure pits, biogas plants and landfill</li>
<li>Pulp and paper mills, tanneries and ships' holds</li>
<li>Anywhere acids can meet sulfides, including waste tanks</li>
</ul>
<p>It's <strong>slightly heavier than air</strong>, so it can collect in pits, trenches, bunds and the bottom of tanks. It's also flammable, from about 4% in air.</p>
<h2>How to set your H2S alarms</h2>
<p>There's no single worldwide setting. A common approach uses two levels:</p>
<table>
<thead>
<tr>
<th>Alarm</th>
<th>How to choose it</th>
<th>What people do</th>
</tr>
</thead>
<tbody>
<tr>
<td>Low</td>
<td>At or below the short-term limit you work to, often 5 or 10 ppm</td>
<td>Stop work, leave the area, report it</td>
</tr>
<tr>
<td>High</td>
<td>Well below 100 ppm, often 10 to 20 ppm</td>
<td>Evacuate upwind, call the emergency team</td>
</tr>
</tbody>
</table>
<p>Write your settings into the site procedure and tell contractors what they are. Then look after the monitors:</p>
<ul>
<li><strong>Wear it in the breathing zone,</strong> on the collar or chest and outside the jacket.</li>
<li><strong>Bump test it</strong> before each day's use, to prove that the sensor and alarm respond to gas.</li>
<li><strong>Calibrate it</strong> as the manufacturer says.</li>
<li><strong>Never switch off or silence</strong> an alarm because it "keeps going off". That's the monitor working.</li>
</ul>
<h2>Controls, in the right order</h2>
<ol>
<li><strong>Remove it:</strong> flush, drain or treat before opening equipment.</li>
<li><strong>Contain it:</strong> closed drains, closed sampling, sound seals.</li>
<li><strong>Ventilate it:</strong> prove the airflow with readings, and don't assume it.</li>
<li><strong>Detect it:</strong> fixed detectors where gas could collect, and personal monitors for everyone in the area.</li>
<li><strong>Control the work:</strong> permits, a wind sock, two escape routes and nobody working alone.</li>
<li><strong>Protect the person:</strong> choose breathing apparatus from the risk assessment.</li>
</ol>
<p><strong>A filter mask isn't the answer for high or unknown levels.</strong> At or above 100 ppm, or when the level is unknown, NIOSH calls for full-facepiece breathing apparatus that supplies clean air under positive pressure.</p>
<h2>When someone collapses</h2>
<p>The urge to run in is natural, and it kills rescuers. Teach everyone this sequence:</p>
<ol>
<li><strong>Stop.</strong> Assume the gas is still there.</li>
<li><strong>Raise the alarm</strong> and give the exact location.</li>
<li><strong>Move away,</strong> across the wind and then upwind, to the muster point.</li>
<li><strong>Account for everyone.</strong></li>
<li><strong>Only a trained team wearing breathing apparatus goes in.</strong></li>
<li>Once the casualty is in clean air, trained first aiders start care while the ambulance is on its way.</li>
</ol>
<p>In April 2026, two workers died after a hydrogen sulfide release at a plant in Institute, West Virginia. According to the US Chemical Safety Board, they had gone to help colleagues. The plant didn't provide personal gas monitors.</p>
<h2>Before you start work: a 60-second check</h2>
<ul>
<li>Could H2S be here, or could this job create it?</li>
<li>Has my monitor been bump tested today?</li>
<li>Which way is the wind blowing?</li>
<li>What are my two ways out?</li>
<li>Who comes for me, and are they ready now?</li>
</ul>
<h2>Frequently asked questions</h2>
<h3>What is the safe limit for H2S?</h3>
<p>It depends on the country. The ACGIH guideline is 1 ppm over 8 hours, Great Britain uses 5 ppm over 8 hours, and US OSHA sets a 20 ppm ceiling for general industry and 10 ppm over 8 hours for construction.</p>
<h3>What level of H2S is fatal?</h3>
<p>At 500 to 700 ppm people can collapse within 5 minutes and die within an hour. At 700 to 1,000 ppm they can lose consciousness within one or two breaths.</p>
<h3>Can you smell H2S?</h3>
<p>Yes at low levels, but at around 100 ppm you lose your sense of smell within minutes. Never use smell as a warning.</p>
<h3>Is H2S heavier than air?</h3>
<p>Yes, slightly. It can collect in low places such as pits, trenches and tank bottoms.</p>
<h2>Next steps</h2>
<p>Entering a tank or pit? Use the <a href="/toolbox-talks/confined-space/">confined space toolbox talk</a>. Mixing or disposing of chemicals? Check the <a href="/articles/chemical-compatibility-chart/">chemical compatibility chart</a>. Work out an average exposure with the <a href="/calculators/#twa">8-hour TWA calculator</a>. What alarm settings does your site use? <a href="{DISC}">Tell the community</a>.</p>
<p><em>This article is general guidance. It doesn't replace H2S training, your site's procedures or the law where you work.</em></p>
<h2>Sources</h2>
<ul>
<li>OSHA, <a href="https://osha.gov/hydrogen-sulfide/standards">Hydrogen sulfide: standards</a> and <a href="https://www.osha.gov/hydrogen-sulfide/hazards">hazards</a></li>
<li>NIOSH, <a href="https://cdc.gov/niosh/npg/npgd0337.html">Pocket guide: hydrogen sulfide</a></li>
<li>UK government, <a href="https://www.gov.uk/government/publications/hydrogen-sulphide-properties-incident-management-and-toxicology/hydrogen-sulphide-toxicological-overview">Hydrogen sulphide toxicological overview</a> (HSE EH40 limits)</li>
<li>US Chemical Safety Board, <a href="https://www.csb.gov/us-chemical-safety-board-issues-update-on-investigation-of-fatal-april-2026-hydrogen-sulfide-release-at-catalyst-refiners-facility-in-west-virginia/">Catalyst Refiners investigation</a></li>
</ul>
'''),
 dict(slug='trir-ltifr-calculation', title='TRIR and LTIFR: how to calculate them and what counts',
  topic='Safety', mins=5,
  desc='The TRIR, LTIFR and DART formulas with a worked example, what makes a case recordable, 2025 industry averages and the mistakes to avoid.',
  faq=[('How do you calculate TRIR?',
  'Multiply the number of recordable cases by 200,000, then divide by the total hours worked. For example, 6 cases in 500,000 hours gives a TRIR of '
  '2.4.'),
 ('What is the difference between TRIR and LTIFR?',
  'TRIR counts all recordable cases, usually per 200,000 hours. LTIFR counts only lost-time injuries, usually per 1,000,000 hours.'),
 ('What is a good TRIR?',
  'One below the average for your industry, based on honest reporting. The average for US private industry was 2.3 in 2025, and 2.0 in '
  'construction.'),
 ('Is a first aid case included in TRIR?',
  "No. Cases that need only first aid aren't recordable under OSHA rules, so they don't count towards TRIR.")],
  body='''
<p><strong>TRIR = recordable cases × 200,000 ÷ hours worked. LTIFR = lost-time injuries × 1,000,000 ÷ hours worked.</strong> The two numbers count different injuries over different hours, so you can't compare one with the other.</p>
<p>Clients ask for these rates in almost every tender. This guide shows how to work them out, what counts, and how to avoid the mistakes that get a bid questioned. To skip the arithmetic, use our free <a href="/calculators/#rates">incident rate calculator</a>.</p>
<h2>The formulas</h2>
<table>
<thead>
<tr>
<th>Rate</th>
<th>Formula</th>
<th>What it tells you</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>TRIR</strong> (total recordable incident rate)</td>
<td>Recordable cases × 200,000 ÷ hours</td>
<td>How often people need more than first aid</td>
</tr>
<tr>
<td><strong>LTIFR</strong> (lost-time injury frequency rate)</td>
<td>Lost-time injuries × 1,000,000 ÷ hours</td>
<td>How often people are too hurt to work</td>
</tr>
<tr>
<td><strong>DART</strong></td>
<td>Cases with days away, restriction or transfer × 200,000 ÷ hours</td>
<td>How often an injury changes someone's work</td>
</tr>
<tr>
<td><strong>Severity rate</strong></td>
<td>Days lost × base ÷ hours</td>
<td>How serious the injuries are</td>
</tr>
</tbody>
</table>
<p><strong>Why 200,000?</strong> It's the hours that 100 people work in a year: 100 people × 40 hours × 50 weeks. A TRIR of 2.0 means about 2 recordable cases for every 100 full-time workers.</p>
<h2>Worked example</h2>
<p>A contractor has 250 people who worked <strong>500,000 hours</strong> this year. It had 6 recordable cases. Two of them were lost-time injuries, and one more led to restricted work.</p>
<table>
<thead>
<tr>
<th>Rate</th>
<th>Calculation</th>
<th>Result</th>
</tr>
</thead>
<tbody>
<tr>
<td>TRIR</td>
<td>6 × 200,000 ÷ 500,000</td>
<td><strong>2.4</strong></td>
</tr>
<tr>
<td>DART</td>
<td>3 × 200,000 ÷ 500,000</td>
<td><strong>1.2</strong></td>
</tr>
<tr>
<td>LTIFR</td>
<td>2 × 1,000,000 ÷ 500,000</td>
<td><strong>4.0</strong></td>
</tr>
</tbody>
</table>
<p>The LTIFR looks worse than the TRIR, even though it counts fewer injuries. That's only because of the bigger base. <strong>Always write the base next to the number.</strong></p>
<p><strong>To convert between bases,</strong> multiply a rate per 200,000 hours by 5 to get the rate per million, or divide by 5 to go back.</p>
<h2>What counts as a recordable case?</h2>
<p>Under US OSHA rules, a new work-related injury or illness is recordable if it leads to any of these:</p>
<ul>
<li>Death</li>
<li>Days away from work</li>
<li>Restricted work or a transfer to another job</li>
<li>Medical treatment beyond first aid</li>
<li>Loss of consciousness</li>
<li>A significant injury or illness diagnosed by a doctor or other licensed professional, such as a broken bone</li>
</ul>
<h2>First aid or medical treatment?</h2>
<p>This is the question behind most arguments.</p>
<table>
<thead>
<tr>
<th>Usually first aid (not recordable)</th>
<th>Medical treatment (recordable)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Cleaning a wound, a plaster or butterfly strips</td>
<td>Stitches, staples or wound glue</td>
</tr>
<tr>
<td>Non-prescription medicine at normal strength</td>
<td>Prescription medicine</td>
</tr>
<tr>
<td>Hot or cold packs</td>
<td>Physiotherapy or chiropractic treatment</td>
</tr>
<tr>
<td>An elastic bandage</td>
<td>A rigid support used to immobilise</td>
</tr>
<tr>
<td>A tetanus injection</td>
<td>Other vaccines given as treatment</td>
</tr>
<tr>
<td>Flushing something out of the eye</td>
<td>Removing something stuck in the eye by other means</td>
</tr>
<tr>
<td>Drinking fluids for heat stress</td>
<td>Intravenous fluids</td>
</tr>
</tbody>
</table>
<p>What matters is the treatment, not who gave it. A doctor applying a plaster is still first aid. <strong>Never change someone's treatment to protect a number.</strong></p>
<h2>Which hours should you count?</h2>
<ul>
<li><strong>Count hours actually worked,</strong> including overtime.</li>
<li><strong>Leave out</strong> holidays, sick leave and other paid time off.</li>
<li><strong>Contractors:</strong> report them separately or include both their hours and their injuries. Never include one without the other.</li>
<li><strong>Don't guess from headcount</strong> if you have timesheets. Overtime on a busy project can change the hours a lot.</li>
</ul>
<h2>What is a good TRIR?</h2>
<p>Compare yourself with your own industry. These are US private industry rates for 2025, from the Bureau of Labor Statistics:</p>
<table>
<thead>
<tr>
<th>Industry</th>
<th>Recordable cases per 100 full-time workers</th>
</tr>
</thead>
<tbody>
<tr>
<td>Transportation and warehousing</td>
<td>4.4</td>
</tr>
<tr>
<td>Health care and social assistance</td>
<td>3.2</td>
</tr>
<tr>
<td>Retail</td>
<td>2.8</td>
</tr>
<tr>
<td>Manufacturing</td>
<td>2.5</td>
</tr>
<tr>
<td><strong>All private industry</strong></td>
<td><strong>2.3</strong></td>
</tr>
<tr>
<td>Construction</td>
<td>2.0</td>
</tr>
<tr>
<td>Utilities</td>
<td>1.7</td>
</tr>
<tr>
<td>Mining, oil and gas extraction</td>
<td>1.1</td>
</tr>
</tbody>
</table>
<p>Be careful with comparisons across countries. India, the Gulf and the UK use different definitions of a reportable injury, so the same accident may count in one place and not in another.</p>
<h2>Why a small company's rate jumps around</h2>
<p>A firm of 20 people works about 40,000 hours a year. <strong>One</strong> stitched finger gives it a TRIR of 5.0, more than double the US average. No injuries gives it 0. Neither number says much about how safe it is.</p>
<p>If you're small, use a three-year average and show the raw numbers beside the rate. Explain what you changed after each case. A sensible client will learn more from that than from the decimal.</p>
<h2>Five mistakes that get noticed</h2>
<ol>
<li>Not stating the base, so nobody knows what the rate means</li>
<li>Using planned hours instead of hours worked</li>
<li>Counting contractors' hours but not their injuries</li>
<li>Classing a case as first aid when it had stitches</li>
<li>Comparing your TRIR with someone else's LTIFR</li>
</ol>
<h2>Use the rate, but don't worship it</h2>
<p>An injury rate looks backwards. It counts a cut finger and a crushed hand as one each, and it can fall because people have stopped reporting. Tie a bonus to it and you may buy silence.</p>
<p>Report it next to measures of what you're doing to prevent harm, such as actions closed on time and critical controls checked. Our guide to <a href="/articles/leading-and-lagging-indicators/">leading and lagging indicators</a> shows how to choose them.</p>
<h2>Frequently asked questions</h2>
<h3>How do you calculate TRIR?</h3>
<p>Multiply the number of recordable cases by 200,000, then divide by the total hours worked. For example, 6 cases in 500,000 hours gives a TRIR of 2.4.</p>
<h3>What is the difference between TRIR and LTIFR?</h3>
<p>TRIR counts all recordable cases, usually per 200,000 hours. LTIFR counts only lost-time injuries, usually per 1,000,000 hours.</p>
<h3>What is a good TRIR?</h3>
<p>One below the average for your industry, based on honest reporting. The average for US private industry was 2.3 in 2025, and 2.0 in construction.</p>
<h3>Is a first aid case included in TRIR?</h3>
<p>No. Cases that need only first aid aren't recordable under OSHA rules, so they don't count towards TRIR.</p>
<h2>Next steps</h2>
<p>Work out your own figures with the <a href="/calculators/#rates">incident rate calculator</a>, and catch problems before they become injuries with <a href="/articles/near-miss-reporting/">near miss reporting</a>. Not sure whether a case is recordable? <a href="{DISC}">Ask the community</a>, without naming the person or the company.</p>
<h2>Sources</h2>
<ul>
<li>OSHA, <a href="https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.7/">29 CFR 1904.7, general recording criteria</a></li>
<li>US Bureau of Labor Statistics, <a href="https://www.bls.gov/opub/ted/2026/workplace-injuries-and-illnesses-rate-was-2-3-cases-per-100-workers-in-2025.htm">Injury and illness rates in 2025</a></li>
</ul>
'''),
 dict(slug='job-hazard-analysis', title='Job hazard analysis (JHA): a step-by-step guide with a free template',
  topic='Safety', mins=6,
  desc='How to do a job hazard analysis in 6 steps, with a worked example, the hierarchy of controls and a free JHA template to fill in on screen.',
  faq=[('Is a job hazard analysis required by OSHA?',
  "OSHA doesn't require a JHA for every job, but several OSHA standards require a hazard assessment (for example, the PPE standard requires a "
  'workplace hazard assessment), and a JHA is one of the most common ways to meet that duty and show due diligence.'),
 ('What is the difference between a JHA and a JSA?',
  'Nothing important. Job hazard analysis and job safety analysis are two names for the same step-by-step method. JSA is common in oil and gas and '
  'construction.'),
 ('How often should a JHA be reviewed?',
  'After any incident or near miss on that job, and whenever the equipment, materials or method change. OSHA also advises periodic reviews. Once a '
  'year is a sensible default.'),
 ('Who should sign a JHA?',
  "The person who prepared it, the supervisor responsible for the work and the workers who'll do the job. Signing shows they've reviewed it, not "
  'just received it.')],
  body='''
<p>A <strong>job hazard analysis (JHA)</strong> is a simple method for breaking a job into its steps, finding the hazards in each step, and deciding how to control them before anyone gets hurt. You may also hear it called a <strong>job safety analysis (JSA)</strong>, a task hazard analysis or a task risk assessment. The names differ by industry and country, but the idea is the same: look at the work as it's actually done, one step at a time.</p>
<p>This guide covers when to do a JHA, the six steps, a worked example and a free template. It follows the approach in OSHA's own guide, <a href="https://www.osha.gov/sites/default/files/publications/osha3071.pdf">Job Hazard Analysis (OSHA 3071)</a>, and works just as well under ISO 45001 or any other national system.</p>
<h2>When to do a job hazard analysis</h2>
<p>You can't analyse every task at once, so start with the jobs most likely to hurt someone:</p>
<ul>
<li>Jobs with the <strong>highest injury or illness rates</strong>, or with recent incidents and near misses</li>
<li>Jobs where a <strong>single mistake could cause a serious injury or death</strong>, even if nothing has happened yet (confined spaces, lockout, work at height, line breaking)</li>
<li><strong>New jobs</strong>, or jobs that changed because of new equipment, materials or procedures</li>
<li><strong>Complex jobs</strong> that need written instructions</li>
<li><strong>Rarely done jobs</strong>, such as shutdowns, decommissioning and annual maintenance, where people's memory of the hazards is weakest</li>
</ul>
<h2>Who should do it</h2>
<p>A JHA done alone at a desk misses things. Do it <strong>with the people who do the job</strong>. They know the shortcuts, the awkward positions and the "we always do it this way" steps that never made it into the procedure. A supervisor or EHS professional leads, and an experienced worker walks through the task. Involving workers also makes them far more likely to follow the controls you agree on.</p>
<h2>How to do a job hazard analysis in 6 steps</h2>
<h3>1. Pick the job and set its boundaries</h3>
<p>Choose one job, for example "Replace the mechanical seal on Pump P-101". Keep it narrow. "Pump maintenance" is too broad to analyse well.</p>
<h3>2. Break the job into steps</h3>
<p>Watch the job being done, or walk through it with the worker, and list each step in order. Start each step with an action verb ("Isolate", "Drain", "Lift"). Aim for roughly 5 to 15 steps. Too few and you hide hazards. Too many and the JHA becomes a procedure nobody reads.</p>
<h3>3. Identify the hazards in each step</h3>
<p>For each step, ask:</p>
<ul>
<li>What can go wrong? What could the worker be struck by, caught in, or fall from?</li>
<li>What energy is present: electrical, mechanical, hydraulic, pneumatic, thermal, chemical, gravity?</li>
<li>What could they breathe, touch or swallow? Is there noise, heat, cold or vibration?</li>
<li>Is there lifting, twisting, repetition or an awkward posture?</li>
<li>What happens if the step is done out of order, or if something unexpected happens?</li>
</ul>
<p>Write each hazard as a short "what could happen" statement, such as "Released pressure sprays hot process fluid onto the face".</p>
<h3>4. Rate the risk</h3>
<p>Many teams rate each hazard by <strong>likelihood</strong> and <strong>severity</strong> on a simple 1 to 5 scale and multiply them. A rating isn't required by OSHA, but it helps you decide which hazards need stronger controls first and shows reviewers why.</p>
<h3>5. Choose controls using the hierarchy of controls</h3>
<p>For each hazard, work down the <strong>hierarchy of controls</strong> and pick the most effective option that's practical:</p>
<ol>
<li><strong>Elimination</strong>: remove the hazard (do the task at ground level instead of at height).</li>
<li><strong>Substitution</strong>: use something less hazardous (a water-based cleaner instead of a solvent).</li>
<li><strong>Engineering controls</strong>: isolate people from the hazard (guards, local exhaust ventilation, interlocks).</li>
<li><strong>Administrative controls</strong>: change how people work (permits, lockout procedures, job rotation, training).</li>
<li><strong>Personal protective equipment (PPE)</strong>: the last line of defence (gloves, face shield, respirator).</li>
</ol>
<p>PPE alone is rarely an acceptable answer for a serious hazard. If your JHA has "wear PPE" as the only control on a high-risk step, look again.</p>
<h3>6. Review, communicate and update</h3>
<p>Go over the finished JHA with everyone who does the job, ideally at the work location. Keep it where the work happens, not in a binder in the office. Review it <strong>after any incident or near miss</strong>, when the job or equipment changes, and at regular intervals. Once a year is a sensible default.</p>
<h2>Job hazard analysis example</h2>
<p><strong>Job:</strong> Replace the mechanical seal on a centrifugal pump in a chemical plant</p>
<table>
<thead>
<tr>
<th>Step</th>
<th>Hazard</th>
<th>Risk (L×S)</th>
<th>Controls</th>
</tr>
</thead>
<tbody>
<tr>
<td>1. Isolate the pump</td>
<td>Unexpected start-up causes caught-in injury</td>
<td>2×5 = 10</td>
<td>Lockout/tagout on the motor; try-start test; personal lock for every worker</td>
</tr>
<tr>
<td>2. Close and blind suction and discharge valves</td>
<td>Valve passes, process fluid enters pump</td>
<td>3×4 = 12</td>
<td>Double block and bleed where available; line blinds; permit sign-off</td>
</tr>
<tr>
<td>3. Drain and depressurise</td>
<td>Hot or corrosive fluid sprays onto face and hands</td>
<td>3×4 = 12</td>
<td>Drain to closed system; verify zero pressure on gauge; face shield and chemical gloves</td>
</tr>
<tr>
<td>4. Remove coupling guard and coupling</td>
<td>Hand pinched or cut</td>
<td>3×2 = 6</td>
<td>Correct tools; cut-resistant gloves</td>
</tr>
<tr>
<td>5. Lift out the seal housing</td>
<td>Back strain; dropped part on foot</td>
<td>3×3 = 9</td>
<td>Use a lifting aid for items over 20 kg; safety footwear</td>
</tr>
<tr>
<td>6. Fit new seal and reassemble</td>
<td>Wrong seal fitted, leak at start-up</td>
<td>2×4 = 8</td>
<td>Check part number against the data sheet; second-person check</td>
</tr>
<tr>
<td>7. Remove locks and restart</td>
<td>Restart with guard missing or people in the area</td>
<td>2×5 = 10</td>
<td>Guard check; area clear; supervisor sign-off before removing the last lock</td>
</tr>
</tbody>
</table>
<h2>Free JHA template</h2>
<p>Use our free <a href="/templates/job-safety-analysis/">job safety analysis template</a>. You can fill it in on screen, then print it or save it as a PDF. It has space for each step, its hazards, the controls and who is responsible.</p>
<p>If your company scores risk, add likelihood and severity from 1 to 5 for each hazard. The <a href="/calculators/#risk">risk matrix calculator</a> turns the two scores into a risk level.</p>
<h2>JHA vs JSA vs risk assessment</h2>
<table>
<thead>
<tr>
<th></th>
<th>JHA / JSA</th>
<th>Risk assessment</th>
</tr>
</thead>
<tbody>
<tr>
<td>Focus</td>
<td>One specific task, step by step</td>
<td>A whole activity, area or process</td>
</tr>
<tr>
<td>Who uses it</td>
<td>The crew doing the job</td>
<td>EHS teams and managers</td>
</tr>
<tr>
<td>Detail</td>
<td>High: every step</td>
<td>Broader, often with more formal risk scoring</td>
</tr>
<tr>
<td>Common terms</td>
<td>JHA (US, OSHA), JSA (oil and gas, construction)</td>
<td>Risk assessment (UK, EU, ISO 45001)</td>
</tr>
</tbody>
</table>
<p>In practice, JHA and JSA mean the same thing. A site-wide risk assessment often points to the tasks that need a JHA.</p>
<h2>Common mistakes</h2>
<ul>
<li>Writing the JHA without talking to the people who do the job</li>
<li>Steps so broad ("Do maintenance") that the hazards are hidden</li>
<li>Relying on PPE and "be careful" instead of better controls</li>
<li>Never updating it after a near miss or a change</li>
<li>Filing it away instead of using it in the pre-job briefing</li>
</ul>
<h2>Frequently asked questions</h2>
<h3>Is a job hazard analysis required by OSHA?</h3>
<p>OSHA doesn't require a JHA for every job, but several OSHA standards require a hazard assessment (for example, the PPE standard requires a workplace hazard assessment), and a JHA is one of the most common ways to meet that duty and show due diligence.</p>
<h3>What is the difference between a JHA and a JSA?</h3>
<p>Nothing important. Job hazard analysis and job safety analysis are two names for the same step-by-step method. JSA is common in oil and gas and construction.</p>
<h3>How often should a JHA be reviewed?</h3>
<p>After any incident or near miss on that job, and whenever the equipment, materials or method change. OSHA also advises periodic reviews. Once a year is a sensible default.</p>
<h3>Who should sign a JHA?</h3>
<p>The person who prepared it, the supervisor responsible for the work and the workers who'll do the job. Signing shows they've reviewed it, not just received it.</p>
<h2>Next steps</h2>
<p>Choosing controls? Read <a href="/articles/hierarchy-of-controls-in-practice/">the hierarchy of controls in practice</a>. Isolating equipment? Follow the <a href="/articles/lockout-tagout-procedure/">lockout/tagout procedure</a>. Have a task you're not sure how to break down? <a href="{DISC}">Ask the community</a>.</p>
<h2>Sources</h2>
<ul>
<li>OSHA, <a href="https://www.osha.gov/sites/default/files/publications/osha3071.pdf">Job Hazard Analysis (OSHA 3071)</a></li>
</ul>
'''),
 dict(slug='what-is-ehs', title='What is EHS? Meaning, roles, credentials and careers',
  topic='Careers & certifications', mins=4,
  desc='EHS means environment, health and safety. Learn what EHS professionals do, the main job titles, the certifications employers ask for and how to start.',
  faq=[('What does EHS stand for?',
  "Environment, Health and Safety. It covers protecting workers' safety and health and protecting the environment from a company's operations."),
 ('What is the difference between EHS and HSE?',
  'None in practice. Both cover the same field. EHS is more common in North America and HSE in the UK, Europe, the Middle East and India.'),
 ('What does an EHS manager do?',
  "An EHS manager runs a site's or company's environment, health and safety programme: making sure it meets the law, managing risk assessments and "
  'incident investigations, training staff and reporting performance to leadership.'),
 ('Is EHS a good career?',
  'EHS roles exist in almost every industry and region, from construction and manufacturing to energy, healthcare and technology. In the US, the '
  'Bureau of Labor Statistics projects 19% growth in health and safety specialist and technician jobs from 2025 to 2035, against 3% for all jobs.')],
  body='''
<p><strong>EHS stands for Environment, Health and Safety.</strong> It's the field, and the team inside a company, that keeps people from being hurt or made ill by their work and keeps the business from harming the environment. EHS professionals find hazards, make sure the company meets the law, investigate incidents and build the systems that stop them happening again.</p>
<p>You'll see the same field under several names:</p>
<table>
<thead>
<tr>
<th>Term</th>
<th>Stands for</th>
<th>Where it's common</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>EHS</strong></td>
<td>Environment, Health and Safety</td>
<td>North America, global corporations</td>
</tr>
<tr>
<td><strong>HSE</strong></td>
<td>Health, Safety and Environment</td>
<td>UK, Europe, Middle East, India, oil and gas</td>
</tr>
<tr>
<td><strong>SHE</strong> / <strong>HSE&amp;Q</strong></td>
<td>Safety, Health and Environment / plus Quality</td>
<td>Africa, manufacturing</td>
</tr>
<tr>
<td><strong>OHS</strong> / <strong>OSH</strong></td>
<td>Occupational Health and Safety</td>
<td>Australia, Canada, ILO and ISO usage</td>
</tr>
<tr>
<td><strong>EHSS</strong> / <strong>ESG</strong></td>
<td>Adds Sustainability / Environmental, Social and Governance</td>
<td>Companies that combine safety with sustainability reporting</td>
</tr>
</tbody>
</table>
<p>Whatever the label, the job is the same three things.</p>
<h2>The three parts of EHS</h2>
<h3>Environment</h3>
<p>Keeping the business within its environmental permits and limits: air emissions, wastewater, hazardous waste, chemical storage, spills and, increasingly, carbon and climate reporting. Frameworks include environmental permits, ISO 14001 and sustainability reporting standards such as the EU's CSRD and the ISSB standards.</p>
<h3>Health (occupational health)</h3>
<p>Protecting workers from illness caused by their work, which often shows up years later: noise, dust, chemical exposure, heat stress, ergonomics and, more and more, psychosocial risks such as stress and fatigue. Industrial hygienists measure exposures and design controls.</p>
<h3>Safety</h3>
<p>Preventing injuries and fatalities: machine guarding, lockout/tagout, work at height, confined spaces, process safety, contractor safety and emergency response. Core tools include the <a href="/articles/job-hazard-analysis/">job hazard analysis</a>, permits to work, inspections and incident investigation. The main management system standard is <strong>ISO 45001</strong>.</p>
<h2>What does an EHS professional do?</h2>
<p>A typical week can include:</p>
<ul>
<li>Walking the site to spot hazards and talk with workers</li>
<li>Running or reviewing job hazard analyses and risk assessments</li>
<li>Investigating incidents and near misses and tracking the corrective actions</li>
<li>Training workers and supervisors</li>
<li>Keeping permits, inspections and records up to date for regulators (OSHA in the US, HSE in the UK and their equivalents elsewhere)</li>
<li>Reporting safety and environmental performance to management, using both lagging indicators (injury rates) and leading indicators (inspections done, actions closed)</li>
<li>Supporting audits for ISO 45001, ISO 14001 or customer requirements</li>
</ul>
<h2>Common EHS job titles</h2>
<table>
<thead>
<tr>
<th>Level</th>
<th>Typical titles</th>
</tr>
</thead>
<tbody>
<tr>
<td>Entry</td>
<td>EHS coordinator, safety officer, HSE technician, environmental technician</td>
</tr>
<tr>
<td>Mid</td>
<td>EHS specialist, safety engineer, industrial hygienist, environmental compliance specialist, process safety engineer</td>
</tr>
<tr>
<td>Senior</td>
<td>EHS manager, HSE manager, site safety manager</td>
</tr>
<tr>
<td>Leadership</td>
<td>EHS director, head of HSE, VP of EHS and sustainability</td>
</tr>
</tbody>
</table>
<h2>EHS certifications employers ask for</h2>
<table>
<thead>
<tr>
<th>Credential</th>
<th>Issued by</th>
<th>Best known in</th>
<th>Suits</th>
</tr>
</thead>
<tbody>
<tr>
<td>ASP / CSP (Associate / Certified Safety Professional)</td>
<td>BCSP</td>
<td>US, Middle East, global employers</td>
<td>Safety generalists and managers</td>
</tr>
<tr>
<td>CIH (Certified Industrial Hygienist)</td>
<td>BGC (formerly ABIH)</td>
<td>US, global</td>
<td>Occupational health and exposure specialists</td>
</tr>
<tr>
<td>CHMM (Certified Hazardous Materials Manager)</td>
<td>IHMM</td>
<td>US</td>
<td>Environmental and hazardous materials roles</td>
</tr>
<tr>
<td>NEBOSH IGC and Diplomas</td>
<td>NEBOSH</td>
<td>UK, Middle East, India, Africa, Asia</td>
<td>Safety officers through to senior advisers</td>
</tr>
<tr>
<td>IOSH membership (Tech, Grad, CMIOSH)</td>
<td>IOSH</td>
<td>UK and internationally</td>
<td>Professional standing for HSE practitioners</td>
</tr>
<tr>
<td>CRSP</td>
<td>BCRSP</td>
<td>Canada</td>
<td>Safety professionals in Canada</td>
</tr>
<tr>
<td>ISO 45001 / 14001 lead auditor</td>
<td>Various training bodies</td>
<td>Global</td>
<td>Auditors and system managers</td>
</tr>
</tbody>
</table>
<p>Which one is right depends on where you work and where you want to go. Our guides cover the <a href="/articles/csp-certification-requirements-cost/">CSP</a>, the <a href="/articles/nebosh-igc-guide-2026-changes/">NEBOSH IGC</a> and the <a href="/articles/route-to-cmiosh-for-indian-and-gulf-professionals/">route to CMIOSH</a> in detail.</p>
<h2>How to start a career in EHS</h2>
<ol>
<li><strong>Get a foundation qualification.</strong> A degree in occupational safety, environmental science or engineering helps, but many people move in from operations, maintenance or the military with a certificate such as NEBOSH IGC or OSHA 30-hour training.</li>
<li><strong>Get field experience.</strong> Most senior credentials, such as the CSP, require years of professional safety experience.</li>
<li><strong>Pick a direction.</strong> Generalist safety, industrial hygiene, process safety, environmental compliance or sustainability.</li>
<li><strong>Earn a recognised credential</strong> that employers in your region ask for.</li>
<li><strong>Find a mentor and a community.</strong> EHS can be a lonely role when you're the only safety person on site. Talking problems through with peers is how most practitioners learn fastest.</li>
</ol>
<h2>Frequently asked questions</h2>
<h3>What does EHS stand for?</h3>
<p>Environment, Health and Safety. It covers protecting workers' safety and health and protecting the environment from a company's operations.</p>
<h3>What is the difference between EHS and HSE?</h3>
<p>None in practice. Both cover the same field. EHS is more common in North America and HSE in the UK, Europe, the Middle East and India.</p>
<h3>What does an EHS manager do?</h3>
<p>An EHS manager runs a site's or company's environment, health and safety programme: making sure it meets the law, managing risk assessments and incident investigations, training staff and reporting performance to leadership.</p>
<h3>Is EHS a good career?</h3>
<p>EHS roles exist in almost every industry and region, from construction and manufacturing to energy, healthcare and technology. In the US, the Bureau of Labor Statistics projects 19% growth in health and safety specialist and technician jobs from 2025 to 2035, against 3% for all jobs.</p>
<h2>Next steps</h2>
<p>Planning your career? Read <a href="/articles/how-to-become-an-ehs-manager/">how to become an EHS manager</a>, check the <a href="/articles/safety-manager-salary/">safety manager salary guide</a> and compare credentials on the <a href="/exams/">exams and qualifications page</a>. Have a question about getting started? <a href="{DISC}">Ask the community</a>. It's free.</p>
<h2>Sources</h2>
<ul>
<li>US Bureau of Labor Statistics, <a href="https://www.bls.gov/ooh/healthcare/occupational-health-and-safety-specialists-and-technicians.htm">Occupational health and safety specialists and technicians</a></li>
<li>BCSP, <a href="https://www.bcsp.org/credentials-at-a-glance">Credentials At-A-Glance</a></li>
<li>NEBOSH, <a href="https://www.nebosh.org.uk/qualifications/international-general-certificate/">International General Certificate</a></li>
</ul>
'''),
]
