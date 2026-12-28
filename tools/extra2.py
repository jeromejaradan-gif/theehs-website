"""Second wave of content: topic hubs, regulators directory, templates, safety calendar."""

# Topic hubs: slug, title, intro, talk slugs, article slugs, glossary terms, calculator anchors
HUBS = [
 ("work-at-height","Work at height","Falls from height remain one of the biggest causes of workplace deaths. Plan to avoid height work, protect edges collectively, and make sure fall arrest and rescue really work.",
  ["work-at-height"],["hierarchy-of-controls-in-practice","monsoon-hazards-construction-sites"],["Hierarchy of controls","PTW"],[("fall","Fall clearance"),("ladder","Ladder 1-in-4 rule"),("risk","Risk matrix")]),
 ("fire-and-hot-work","Fire and hot work","Hot work, poor housekeeping and electrical faults start most workplace fires. Control ignition sources, fuel and the response.",
  ["hot-work","housekeeping","electrical-safety"],["permit-to-work-that-works"],["PTW","LEL"],[("risk","Risk matrix")]),
 ("confined-spaces","Confined spaces","Oxygen deficiency, toxic gases and engulfment kill entrants and would-be rescuers. Avoid entry, isolate, test, ventilate and plan the rescue.",
  ["confined-space"],["h2s-exposure-limits","permit-to-work-that-works"],["IDLH","LEL","LOTO","PTW"],[("twa","8-hour TWA")]),
 ("chemicals-and-hygiene","Chemicals and occupational hygiene","Exposure to dusts, fumes, vapours and noise causes long-term disease. Identify, measure and control exposure at source.",
  ["ppe"],["h2s-exposure-limits","chemical-compatibility-chart","process-safety-management-14-elements"],["COSHH","OEL","PEL","REL","STEL","TWA","SDS","IDLH"],[("twa","8-hour TWA"),("noise","Noise dose")]),
 ("noise","Noise and hearing","Noise-induced hearing loss is permanent but preventable. Measure dose, reduce at source and protect hearing.",
  ["ppe"],[],["dB(A)","Exchange rate (noise)","TWA"],[("noise","Noise dose & TWA")]),
 ("heat-stress","Heat stress","In hot climates heat illness is a leading seasonal risk for outdoor workers. Measure heat, schedule around it and acclimatise people.",
  ["heat-stress"],["heat-stress-gcc-india","osha-heat-rule-status"],["WBGT"],[("heat","Heat index")]),
 ("electrical-safety","Electrical safety","Electric shock, arc flash and fire. Isolate, prove dead and keep equipment maintained.",
  ["electrical-safety"],["lockout-tagout-procedure","permit-to-work-that-works"],["LOTO","PTW"],[]),
 ("construction","Construction safety","Construction carries some of the highest injury rates worldwide: falls, struck-by, excavations, lifting and electrical work.",
  ["work-at-height","excavation","lifting-operations","electrical-safety","housekeeping"],["hierarchy-of-controls-in-practice","permit-to-work-that-works","monsoon-hazards-construction-sites","contractor-safety-management","year-end-rush-fitout-sites"],["JSA / JHA","PTW","SIF"],[("risk","Risk matrix"),("fall","Fall clearance")]),
 ("ergonomics","Ergonomics and manual handling","Musculoskeletal disorders are among the most common work-related illnesses. Design the task to fit the person.",
  ["manual-handling"],["psychosocial-risk-iso-45003"],["Hierarchy of controls","ISO 45003"],[("niosh","NIOSH lifting equation")]),
 ("management-systems","Management systems and leadership","ISO 45001, risk assessment, incident investigation, indicators and culture: the systems that make safety reliable.",
  [],["leading-and-lagging-indicators","incident-investigation-root-causes","iso-45001-internal-audit-tips","contractor-safety-management","near-miss-reporting","job-hazard-analysis","trir-ltifr-calculation","process-safety-management-14-elements","india-osh-code-guide"],["ISO 45001","ISO 45003","HIRA","Root cause","CAPA","MOC","Just culture","HOP","Safety culture","Leading indicator","Lagging indicator"],[("rates","Incident rates"),("risk","Risk matrix")]),
 ("sustainability-esg","Sustainability and ESG","Environmental performance, emissions and ESG reporting, where EHS data meets the boardroom.",
  [],["ehs-data-in-esg-reporting"],["ESG","BRSR","CSRD","GHG Protocol","GRI 403","Scope 1, 2, 3","Carbon footprint","ISO 14001"],[("carbon","Carbon footprint")]),
 ("careers","Careers and qualifications","Plan your next credential, prepare for exams and grow as an EHS professional.",
  [],["what-is-ehs","how-to-prepare-for-the-csp-exam","csp-certification-requirements-cost","nebosh-igc-guide-2026-changes","safety-manager-salary","how-to-become-an-ehs-manager","leading-and-lagging-indicators"],[],[]),
]

# Regulators: region, country, body, url, note
REGULATORS = [
 ("Global","International","International Labour Organization (ILO)","https://www.ilo.org/topics-and-sectors/safety-and-health-work","Conventions, codes of practice and statistics"),
 ("Global","International","World Health Organization: occupational health","https://www.who.int/health-topics/occupational-health","Workers' health"),
 ("Asia","India","Directorate General Factory Advice Service & Labour Institutes (DGFASLI)","https://dgfasli.gov.in","Factories and docks safety, OSH research and training"),
 ("Asia","India","Ministry of Labour and Employment","https://labour.gov.in","Labour codes, including the OSH and Working Conditions Code"),
 ("Asia","India","Central Pollution Control Board (CPCB)","https://cpcb.nic.in","Air, water and waste regulation"),
 ("Asia","Singapore","Ministry of Manpower: Workplace Safety and Health","https://www.mom.gov.sg/workplace-safety-and-health","WSH Act, codes of practice"),
 ("Asia","Malaysia","Department of Occupational Safety and Health (DOSH)","https://www.dosh.gov.my","OSH Act and guidelines"),
 ("Middle East","United Arab Emirates","Ministry of Human Resources and Emiratisation (MoHRE)","https://www.mohre.gov.ae","Federal labour law, midday break"),
 ("Middle East","United Arab Emirates","Abu Dhabi Public Health Centre (OSH)","https://www.adphc.gov.ae","Abu Dhabi OSH system and codes of practice"),
 ("Middle East","United Arab Emirates","Dubai Municipality","https://www.dm.gov.ae","Dubai codes, construction and environment"),
 ("Middle East","Saudi Arabia","Ministry of Human Resources and Social Development","https://www.hrsd.gov.sa","Labour law and OSH regulations"),
 ("Middle East","Qatar","Ministry of Labour","https://www.mol.gov.qa","Labour law and heat stress rules"),
 ("Middle East","Oman","Ministry of Labour","https://www.mol.gov.om","Labour law and OSH"),
 ("Middle East","Kuwait","Public Authority for Manpower","https://www.pam.gov.kw","Labour law and inspection"),
 ("Middle East","Bahrain","Ministry of Labour","https://www.mol.gov.bh","Labour law and OSH"),
 ("Europe","United Kingdom","Health and Safety Executive (HSE)","https://www.hse.gov.uk","Regulations, ACOPs and guidance"),
 ("Europe","Ireland","Health and Safety Authority (HSA)","https://www.hsa.ie","Regulations and guidance"),
 ("Europe","European Union","EU-OSHA","https://osha.europa.eu","EU directives, guidance and e-tools"),
 ("Americas","United States","Occupational Safety and Health Administration (OSHA)","https://www.osha.gov","Standards, enforcement and guidance"),
 ("Americas","United States","NIOSH","https://www.cdc.gov/niosh/","Research and recommended exposure limits"),
 ("Americas","United States","Environmental Protection Agency (EPA)","https://www.epa.gov","Environmental regulation"),
 ("Americas","Canada","Canadian Centre for Occupational Health and Safety (CCOHS)","https://www.ccohs.ca","OSH Answers fact sheets"),
 ("Oceania","Australia","Safe Work Australia","https://www.safeworkaustralia.gov.au","Model WHS laws and codes"),
 ("Oceania","New Zealand","WorkSafe New Zealand","https://www.worksafe.govt.nz","Health and Safety at Work Act guidance"),
 ("Africa","South Africa","Department of Employment and Labour","https://www.labour.gov.za","OHS Act and regulations"),
]

# Templates: slug, title, intro, columns, blank rows, extra header fields
TEMPLATES = [
 ("risk-assessment","Risk assessment (HIRA)","Identify hazards, who could be harmed, existing controls, risk rating and further action.",
  ["Activity / hazard","Who might be harmed and how","Existing controls","L","S","Risk","Further controls needed","Owner","Due"],8,
  ["Site / department","Assessed by","Date","Review date"]),
 ("job-safety-analysis","Job safety analysis (JSA)","Break the task into steps and identify hazards and controls for each step.",
  ["Step","Task step","Hazards","Controls","Responsible"],10,
  ["Job / task","Location","Prepared by","Reviewed by","Date","PPE required"]),
 ("toolbox-talk-register","Toolbox talk attendance register","Record each talk, who delivered it and who attended.",
  ["No.","Name","Company / trade","ID / badge no.","Signature"],20,
  ["Topic","Delivered by","Date","Time","Location"]),
 ("site-inspection-checklist","Site safety inspection checklist","A general inspection checklist for construction and fit-out sites.",
  ["Item","Yes","No","N/A","Comments / action"],0,
  ["Site","Inspected by","Date","Area"]),
 ("incident-report","Incident and near-miss report","Capture the facts quickly. Investigate root causes separately.",
  ["Field","Details"],0,
  ["Report no.","Reported by","Date of report"]),
 ("hot-work-permit-checklist","Hot work permit checklist","Pre-start checks to attach to your site's hot work permit.",
  ["Check","Yes","No","N/A","Comments"],0,
  ["Permit no.","Location","Work description","Issuer","Receiver","Valid from / to"]),
]
INSPECTION = ["Access routes and walkways clear","Emergency exits and routes clear and signed","Fire extinguishers in place and inspected","First aid kit stocked and first aiders known",
 "Edge protection and guardrails in place","Floor openings covered and marked","Scaffolds tagged and inspected","Ladders in good condition and secured",
 "Excavations supported, barricaded and inspected","Electrical boards closed, RCD tested, cables protected","Portable tools inspected and tagged","Lifting equipment certified and inspected",
 "Hazardous substances stored, labelled, SDS available","Housekeeping acceptable, waste segregated","PPE worn as required","Permits displayed for high-risk work",
 "Welfare facilities clean (toilets, drinking water, rest areas)","Signage and barricades adequate","Lighting adequate","Environmental controls: dust, noise, spill kits"]
INCIDENT = ["Type (injury, illness, near miss, property damage, environmental)","Date and time of incident","Exact location","People involved and witnesses",
 "What happened (facts only)","Injury or damage details","Immediate actions taken","First aid / medical treatment given","Immediate causes (unsafe acts / conditions)",
 "Potential severity (could it have been a SIF?)","Supervisor notified (name, time)","Investigation required? Lead investigator"]
HOTWORK = ["Combustibles removed or protected within the required radius","Floor and wall openings covered","Gas test done where flammable atmosphere possible",
 "Suitable extinguisher at the work location","Fire watch assigned and briefed","Fire alarms / detectors isolated only with authorisation","Equipment, hoses and regulators inspected",
 "Flashback arrestors fitted on gas sets","Screens / fire blankets in place","Adjacent areas checked (above, below, behind walls)","Workers have the right PPE","Fire watch continues after work for the required time"]

# Safety calendar: month, day, name, note
CALENDAR = [
 (3,4,"National Safety Day (India)","Start of National Safety Week, run by the National Safety Council of India."),
 (3,22,"World Water Day","UN observance on water and sanitation."),
 (4,14,"National Fire Service Day (India)","Start of Fire Service Week in India."),
 (4,22,"Earth Day","Global environmental awareness day."),
 (4,28,"World Day for Safety and Health at Work","ILO's annual day, also Workers' Memorial Day."),
 (6,5,"World Environment Day","UN Environment Programme's flagship day."),
 (6,15,"UAE and Saudi midday work ban begins","Outdoor work restricted until 15 September (check each year's announcement)."),
 (9,15,"GCC summer midday restrictions end","UAE, Saudi Arabia and Qatar restrictions end (check each year)."),
 (10,10,"World Mental Health Day","WHO-supported day for mental health awareness."),
]
