You are an independent rater. Score ONE document, the attached Google DeepMind Frontier Safety Framework, against the rubric below.

RULES
1. Use only the attached document. Do not use outside knowledge about the company, do not browse, and do not rely on any other rating of this document.
2. Score every criterion on its own question only.
3. Allowed scores are exactly: 0, 10, 25, 50, 75, 90, 100.
   0 = not mentioned at all
   10 = barely acknowledged, almost no detail
   25 = partially addressed, details sparse
   50 = moderately addressed, structured but with important gaps
   75 = well addressed, substantial detail, minor gaps
   90 = excellent, comprehensive and mature
   100 = highest possible standard
4. Every score above 0 needs a verbatim quote from the document. If you cannot quote supporting text, the score is 0.
5. Discretionary wording ("may", "might", "aim to", "where appropriate") scores lower than firm commitments ("will").
6. Credit what the document says, not what the company probably does.

CRITERIA (id | criterion | what earns credit)
4.1.1 | Risk owners defined for every key risk | Names who ultimately owns each risk in the framework, or at least says responsible executives are designated as owners.
4.1.2 | Management-level risk committee that meets regularly | A named body that decides risk matters; minimum is executives deciding on risk in a structured way.
4.1.3 | Defined go/no-go decision protocols | Clear account of how development and deployment decisions are taken and on what basis.
4.1.4 | Defined incident escalation procedures | Detailed actions after an incident, including limiting harm and sharing information.
4.2.1 | Executive risk officer with sufficient resources | A management role that oversees the risk process without owning the risk, with staff to do it.
4.2.2 | Committee advising management on risk decisions | A governance body with risk expertise that meets regularly and advises management.
4.2.3 | System for tracking and monitoring risks | A way to follow risk levels over time, ideally one dashboard-like place where risk information comes together.
4.2.4 | Designated people who can advise and challenge management | People with risk expertise who can push back on management's risk decisions.
4.2.5 | Risk data aggregated and reported to senior management and Board | States what risk information goes to the Board and senior management, in what format and how often.
4.2.6 | Central risk function | One central team coordinating all risk management processes.
4.3.1 | Internal audit function involved in AI governance | An independent assurance body (usually internal audit) empowered to review risks and controls.
4.3.2 | External auditors involved | Outside reviews of risks, controls and adherence to the framework, ideally fully independent with enough access.
4.4.1 | Board committee overseeing risk decisions | A Board-level body for risk (risk or audit committee); minimum is an active Board role.
4.4.2 | Other governing bodies outside the Board providing oversight | A trust, council or similar outside the Board with a clearly described role.
4.5.1 | Strong tone from the top | Language showing firm commitment to managing the risks of building and deploying its models.
4.5.2 | Strong risk culture | Commits to a risk culture or its ingredients: training, drills, regular framework updates.
4.5.3 | Strong speak-up culture | Clear whistleblowing procedures and a commitment to staff raising non-compliance.
4.6.1 | Reports externally on its risks | Commits to tell the outside world which risks its models pose, and what detail will be given.
4.6.2 | Reports externally on its governance structure | Describes its governance bodies and how they interact; extra credit for a distinct governance section.
4.6.3 | Shares information with industry peers and government bodies | Says what information is shared externally and with whom.
CoP-1 | Framework reviewed at least yearly, with an adherence check and a versioned changelog | Commits to reassess the framework at least every 12 months or on triggers, checks past adherence, and publishes versions with a changelog.
CoP-2 | Resources allocated to all risk roles, overseen by the management body | States that people holding risk responsibilities get staff, budget, information and compute, with management-body oversight.
CoP-3 | Serious incidents documented and reported to authorities within fixed deadlines | Commits to track serious incidents, record a root cause analysis, and report to authorities within stated time limits.
CoP-4 | Incentives and independence that discourage excessive risk-taking | Describes incentives or independence arrangements that keep risk staff from being pushed toward risk-taking.

OUTPUT
Return only a JSON object, with no text before or after it, in this form, with one entry per criterion in the order above (24 entries):

{"document_version": "<version and date printed on the document's cover>",
 "scores": [
  {"id": "4.1.1", "score": 0, "evidence_quote": "", "source": "", "rationale": "one or two sentences"},
  ...
 ]}

"evidence_quote" is verbatim text from the document, at most 60 words. "source" is the section number and page.
