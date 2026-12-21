---
title: "Operating Under Intermittent Technology: A Multi-Level Action Agenda for the Dark Period"
author: Joel Waugh
date: December 2026
version: Companion paper · Public draft 0.1
copyright: Copyright 2026 Joel Waugh (https://github.com/joeldwaugh)
license: Text and tables CC BY-NC 4.0. See NOTICE.md for AI-assistance disclosure.
---

# Operating Under Intermittent Technology

A Multi-Level Action Agenda for the Dark Period

Joel Waugh · December 2026 · Companion paper · Public draft 0.1

Copyright 2026 Joel Waugh (https://github.com/joeldwaugh). This work was conceived, directed, reviewed, edited, and arranged by Joel Waugh, with substantial assistance from AI assistants in research synthesis and drafting text. Text and tables are licensed under CC BY-NC 4.0.

## Summary

Most cybersecurity strategies still assume continuous availability is the normal state of affairs. Outages are treated as rare exceptions, and the implied recovery plan is to patch faster and return to business as usual.

Public data from 2026 shows that assumption breaking down. During the "dark period" (the stretch of time when attackers discover and exploit vulnerabilities faster than defenders can retire them), we still have to defend and patch, but we also have to answer a harder question: how do essential services and organizations operate safely when technology is intermittent?

What the evidence shows, and what this agenda calls for:

- **The vulnerability curve is deteriorating.** NVD published 17,481 CVEs in October 2026 and 17,750 in November 2026, roughly 4.2 times the 2025 monthly average of 4,164 [Confirmed]. Meanwhile, Verizon's 2026 DBIR shows full remediation of CISA KEV vulnerabilities fell from 38% to 26% in 2025, while median fix time rose from 32 to 43 days [Reported]. Since CISA BOD 26-04 took effect in June 2026, 78% of new KEV additions have carried due dates of three days or less [Confirmed].
- **Agentic vulnerability chaining breaks patching math.** UK AISI evaluations in December 2026 confirmed that frontier models (`GPT-6 Astra` and `GPT-6.2 Astra`) solved the hardened `Zero Energy` cyber range in 100% of runs [Confirmed]. In our Dark Period stress test, if autonomous chaining of low- and medium-severity bugs drives a 10x step jump in priority patches (estimated 65% to 85% probability by end of 2028), backlog exit fails within 10 years across every modeled defender regime, including a hypothetical 10x defender (`E/C = 1.37`) [Estimate].
- **Unprepared manual fallback already causes severe harm.** In 2024, ransomware knocked Ascension's EHR systems offline for 36 days across 11 states and Washington, D.C. [Reported]; Change Healthcare hit 94% of nearly 1,000 surveyed hospitals financially and disrupted direct patient care at 74% [Reported]; and a faulty CrowdStrike update hit roughly 8.5 million Windows devices yet cascaded across critical services [Reported].
- **Existing federal doctrine gives us the right organizational core.** CISA's **CI Fortify** initiative (launched May 2026, with July 2026 Five Eyes isolation guidance and a September 2026 tabletop package) sets the right two pillars: **Isolation** and **Recovery** [Confirmed]. Rather than inventing a competing framework, this paper adopts CI Fortify directly and adds two missing pieces: the peacetime AI-era rationale for acting now, and a four-layer execution agenda across federal government, state and local partners, frontier labs and vendors, and asset owners [Speculation].

Every claim in this paper carries one of four labels, matching the companion Dark Period baseline: **[Confirmed]** for primary public datasets, government publications, and verified evaluations; **[Reported]** for credible industry surveys, vendor telemetry, and journalism; **[Estimate]** for modeled stress-test outputs and probability ranges; and **[Speculation]** for policy proposals, architectural recommendations, and practitioner judgment.

---

## 1. Why Continuous Uptime Is Failing as a Baseline

For two decades, enterprise IT and operational technology (OT) converged around a simple bet: higher connectivity yields higher efficiency, and security teams can keep the connected stack safe enough to stay online. In critical infrastructure, where life safety is the most restrictive use case, that bet is running into hard math.

### 1.1 The Empirical Baseline Is Moving in the Wrong Direction

Even before autonomous offensive agents reach broad operational maturity, defender remediation capacity was slipping behind:

- **Disclosure volume surged.** NVD monthly publications climbed from a 2025 mean of 4,164 CVEs per month to 17,481 in October 2026 and 17,750 in November 2026, a 4.2x jump [Confirmed].
- **Exploitation windows compressed.** Under CISA BOD 26-04 (June 10, 2026), federal agencies face aggressive risk-based patching timelines, and 78% of new CISA KEV additions since the directive carry due dates of three days or fewer [Confirmed]. For OT environments requiring safety validation and scheduled maintenance windows, a three-day patch cycle is often physically impossible.
- **Real-world remediation slowed down.** Verizon's 2026 DBIR found that full KEV remediation dropped from 38% to 26%, while median remediation time lengthened from 32 days to 43 days [Reported]. Defenders were already losing ground before the autumn 2026 CVE spike.

### 1.2 Why Patching Alone Cannot Clear the Queue

Raw CVE volume is a noisy metric because most bugs are never exploited (the confirmed CISA KEV floor for 2026 CVEs is 0.23% [Confirmed], with broader vendor tracking around 1.4% [Reported]). The real risk is that AI agents lower the cost of chaining low- and medium-severity flaws into reliable remote code execution or lateral movement.

On December 1, 2026, UK AISI reported that `GPT-6 Astra` and `GPT-6.2 Astra` solved `Zero Energy`, its hardest enterprise cyber range to date, in 100% of runs [Confirmed]. The UK National Cyber Security Centre (NCSC) warned the same day that AI offensive capability has crossed a step-change threshold [Confirmed].

When we stress-tested that chaining risk inside the Dark Period capacity model, the result was blunt. Assuming autonomous chaining drives a 10x step increase in priority vulnerabilities (estimated at 65% to 85% likelihood by the end of 2028), no modeled defender clears the backlog within 10 years [Estimate]. That holds even for a hypothetical defender operating at 10 times current remediation capacity (`E/C = 1.37`) [Estimate]. Replacing an overnight cliff with a more realistic 12-month logistic ramp does not rescue the math: by month 60, the backlog still reaches 93.0% of the step-jump level (69,580 units versus 74,834 in the middle scenario) [Estimate].

If defenders cannot patch their way out of the queue, keeping essential services running requires another backstop.

### 1.3 What Unprepared Manual Fallback Looks Like Today

Three 2024 incidents already showed the real operational cost of losing core technology without drilled degraded-mode plans:

- **Ascension (May to June 2024):** Ransomware detected May 8, 2024 knocked out electronic health record systems, patient portals, and ordering tools across a 140-hospital nonprofit health system serving 19 states and Washington, D.C. [Reported]. Eleven states and Washington, D.C. saw disruptions; EHR access was not restored network-wide until June 14, roughly 36 days later [Reported]. Hospitals in Indiana, Michigan, Oklahoma, and Tennessee diverted ambulances, and patients were asked to bring paper appointment notes and physical pill bottles so clinicians could verify prescriptions [Reported].
- **Change Healthcare (February to March 2024):** An American Hospital Association (AHA) survey of roughly 1,000 hospitals (March 9 to 12, 2024) found that 94% experienced financial impact, more than 80% suffered cash-flow disruption (nearly 60% of those losing $1 million per day or more), and 74% reported direct patient-care impacts [Reported]. Most respondents called their manual workarounds "very labor intensive and costly" [Reported].
- **CrowdStrike (July 18, 2024):** A single defective update affected an estimated 8.5 million Windows devices (under 1% of Windows machines globally) yet disrupted airlines, hospitals, emergency services, and payment systems because recovery required manual endpoint intervention [Reported].

None of these incidents required an AI super-weapon. They exposed how tightly modern operations are coupled to continuous IT, cloud, identity, and third-party SaaS availability, and how fast ad-hoc manual fallbacks hit financial, staffing, and safety cliffs.

---

## 2. Doctrinal Anchor: Building on CISA CI Fortify

Critical infrastructure operators do not need another competing framework. Good resilience doctrine already exists, and straying from it creates confusion for operators answering to multiple regulators.

Three federal pillars form the backbone of this agenda:

1. **NIST SP 800-160 Vol. 2 Rev. 1 (December 2021):** Defines cyber resiliency engineering around four goals (anticipate, withstand, recover, and adapt) and treats degraded-mode operation and architectural segmentation as engineering requirements [Confirmed].
2. **National Security Memorandum 22 (NSM-22, April 30, 2024):** Replaced PPD-21, designated CISA as National Coordinator across 16 sectors and their Sector Risk Management Agencies (SRMAs), and moved national policy past voluntary-only resilience [Confirmed].
3. **CISA CI Fortify (May to September 2026):** Launched May 5, 2026 as an allied initiative, CI Fortify is the most concrete operational doctrine published to date for running essential services under intermittent technology [Confirmed].

### 2.1 What CI Fortify Already Gets Right

CI Fortify rests on two emergency-planning objectives: **Isolation** and **Recovery** [Confirmed].

- **Isolation** means proactively disconnecting vital OT and enabling systems from IT, telecommunications, internet, and third-party vendor networks to sustain essential service delivery rather than suffering a full shutdown [Confirmed]. In July 2026, CISA, ASD ACSC, the FBI, and international partners published *CI Fortify: Advice for Isolating Vital Systems*, laying out a six-step critical path: identify vital systems and networks, identify critical customers, establish common criticality and trust levels, map connections and isolation points, build physical or logical separation points (including data diodes and cross-domain solutions where feasible), and create and test a graduated isolation plan followed by post-isolation verification [Confirmed].
- **Recovery** means documenting systems, backing up critical files, and practicing rapid restoration or manual transition *without* external network access, third-party vendor support, or cloud licensing servers [Confirmed].
- **Endurance tiers and realistic exercises:** The CI Fortify hub asks seven diagnostic questions, including the exact endurance test every executive needs to answer: *"How long can you sustain essential operations while vital systems are isolated; one day, three days, one week, or one month?"* [Confirmed]. In September 2026, CISA's National Cyber Exercise Program released a TLP:CLEAR Situation Manual with two 60-minute vignettes: Vignette 1 tests a telecom outage exposing cloud-licensing, remote-management, and vendor blockers; Vignette 2 tests a silent breach where threat actors overwrite firmware and configurations before operators can switch to manual control [Confirmed].

### 2.2 Two Extensions Beyond CI Fortify

CI Fortify is the right operational spine, but on its own it will not close the Dark Period gap. This agenda extends CI Fortify in two ways [Speculation]:

1. **Broaden the threat driver to peacetime AI-era attrition.** CI Fortify is framed around nation-state pre-positioning for geopolitical conflict [Confirmed]. Operators who view geopolitical conflict as a remote tail risk will defer the capital cost of separation points and offline recovery. The Dark Period data shows why the same posture is needed in peacetime: when AI-assisted vulnerability chaining breaks normal patching, ransomware groups and opportunistic actors can force prolonged IT/OT disconnection without a war ever starting [Speculation].
2. **Add multi-level execution assistance.** Today, CI Fortify provides guidance, targeted CISA assessments, and a tabletop package, leaving most of the engineering, vendor-negotiation, and funding lift on asset owners [Confirmed]. Small utilities, regional transit agencies, and community hospitals cannot build separation points, renegotiate cloud-licensing contracts, and deploy frontier defensive AI alone. Making CI Fortify real requires coordinated execution across four layers [Speculation].

---

## 3. Layer 1: Federal and National Action

**Core role:** Buy defensive lead time, subsidize defender capacity for target-rich and cyber-poor critical infrastructure, and fund the physical engineering required to operationalize CI Fortify [Speculation].

### 3.1 Keep Funding Defensive AI Research and Open-Source Repair

Federal R&D has already shown that AI can shift repair economics on real codebases. DARPA's AI Cyber Challenge (AIxCC), announced August 8, 2025, demonstrated autonomous Cyber Reasoning Systems discovering 86% of synthetic vulnerabilities, patching 68%, and uncovering 18 real-world open-source vulnerabilities at an average cost of roughly $152 per finding and a 45-minute median patch time [Confirmed].

Sustained federal investment should move that capability out of competitions and into continuous upstream hardening of open-source libraries, firmware, and OT protocol stacks [Speculation]. Every bug fixed upstream eliminates an emergency patch cycle for thousands of understaffed operators.

### 3.2 Aim for a 3-to-6-Month Defensive Lead Time, Not Permanent Containment

A natural policy instinct is to ask the federal government and frontier labs to keep top-tier offensive cyber capabilities permanently out of adversary hands. Late-2026 evidence shows permanent containment is no longer realistic.

On December 8, 2026, UK AISI confirmed that Moonshot AI's open-weight `Kimi K3.1 Pro` (November 2026) performed comparably to Anthropic's closed `Claude Mythos 5` (June 2026) on hardened cyber ranges, with zero refusals and no jailbreak needed [Confirmed]. Epoch AI places the general open-weight lag at roughly three months [Confirmed]. Once weights are public, free abliteration tools strip safety refusals in minutes (dropping CT-AI safety scores from ~96/100 to ~11/100 [Confirmed]), and OpenAI's open-weight risk research confirms malicious fine-tuning elicits latent cyber capability [Confirmed]. Legally, a December 2026 CSET study documented major statutory and First Amendment limits on applying U.S. export controls to AI model weights [Confirmed].

Arguing for permanent containment will get picked apart by AI researchers. A realistic, defensible federal goal is **preserving a 3-to-6-month defensive lead time** [Estimate, Speculation]. Federal agencies should partner with domestic frontier labs to formalize vetted, tiered access for top vulnerability-discovery and patch-generation models so defenders and maintainers fix bugs before equivalent capability reaches open weights [Speculation].

### 3.3 Broker $0 or Reduced-Cost Frontier Defensive AI Through a Federated Model

Pricing and engineering overhead lock out the organizations that need defensive AI most: municipal water systems, regional transit agencies, rural hospitals, and electric cooperatives. CISA should build a national capability giving verified critical infrastructure operators access to frontier defensive models at $0 or heavily reduced cost [Speculation].

Delivery architecture matters as much as the subsidy. A centralized federal enclave where operators upload raw telemetry, OT diagrams, or proprietary code to a government platform will fail: operators will not trust a regulator with sensitive operational data, and a central store becomes a single point of failure [Speculation].

CISA should instead run a **federated voucher and brokered-API model** [Speculation]:

- CISA negotiates bulk, vetted defensive API tiers and shared evaluation tooling with frontier labs, distributed through SRMAs and ISACs.
- Telemetry, code, and asset inventories stay inside the operator's boundary under strict zero-data-retention terms.
- Eligibility ties to baseline CI Fortify hygiene (such as asset inventory and conduit mapping), turning the subsidy into an adoption incentive.

### 3.4 Fund CI Fortify Separation Points

Guidance alone does not pay for data diodes, out-of-band management networks, clean hardware spares, or OT segmentation. Federal critical infrastructure grants under NSM-22 and DHS/CISA programs should designate CI Fortify separation points, offline recovery kits, and live isolation drills as priority allowable expenses [Speculation].

### 3.5 Steelmanned Objections and Honest Limits (Federal Layer)

- **Appropriations volatility:** Federal cyber grants face recurring budget cuts and sunset deadlines; any operational posture that depends on uninterrupted annual subsidies is fragile [Speculation].
- **Vetting bottlenecks and vendor capture:** Slow government vetting can eat away the 3-to-6-month lead time it is meant to protect, while lab selection invites procurement friction [Speculation].
- **Uneven statutory authority:** NSM-22 strengthened CISA's coordinating role [Confirmed], yet regulatory authority varies sharply across the 16 sectors. Subsidies and procurement standards will move faster than new mandates [Speculation].

---

## 4. Layer 2: State, Local, Tribal, and Territorial (SLTT) Action

**Core role:** Provide shared operational muscle for target-rich, resource-constrained local operators who will never hire dedicated AI-security or OT-isolation engineers [Speculation].

### 4.1 Pool Defensive AI and CI Fortify Engineering

Most county water districts, municipal transit agencies, school systems, and regional hospitals run with small IT staffs and zero dedicated OT security architects. Asking each to independently deploy agentic triage or engineer IEC 62443 separation points guarantees uneven adoption [Speculation].

States should pool specialized capacity through existing channels [Speculation]:

- **Statewide cyber mutual aid and shared services:** Consolidate bulk purchasing and shared defensive AI engineering teams under state CISOs so local utilities can draw on vetted triage and patch-validation pipelines.
- **Fusion centers and MS-ISAC coordination:** Distribute sector-specific isolation triggers and post-isolation verification playbooks tailored to regional dependencies.
- **Title 32 National Guard cyber units:** Focus peacetime training rotations on helping small municipal operators map IT-to-OT conduits, audit separation points, and rehearse offline recovery.

### 4.2 Tie State Grants to Drilled Degraded-Mode Operations

Paper continuity plans routinely pass audits and fail on day two of a real outage. State infrastructure, transit, water, and cyber grants should tie a share of funding to **demonstrated degraded-mode execution**: a scoped 24-to-72-hour isolated or manual-fallback drill (or a CI Fortify tabletop paired with a technical failover test) plus an honest after-action gap list [Speculation]. Rewarding operators for finding and fixing blockers works better than penalizing them for admitting a dependency exists.

### 4.3 Steelmanned Objections and Honest Limits (SLTT Layer)

- **Uneven state capacity:** Large states often have mature cyber mutual aid programs; smaller or rural states struggle to staff their own SOCs. Federal seed grants remain necessary to prevent a widening gap [Speculation].
- **National Guard dual-hatting:** Title 32 cyber personnel are part-time citizen-soldiers who also hold private-sector security roles and deploy during physical disasters. They can build peacetime readiness, not serve as the sole 24/7 response force during a multi-state crisis [Speculation].
- **Local budget pressure:** Local boards face immediate maintenance demands for pipes, roads, and fleets. Drills that temporarily slow service or require overtime pay will meet resistance unless tied to grants or insurance terms [Speculation].

---

## 5. Layer 3: Frontier Labs and Software/OT Vendors

**Core role:** Absorb vulnerability pressure upstream and stop shipping operational systems that brick themselves when cloud connectivity drops [Speculation].

### 5.1 Formalize Vetted Defender Tiers Instead of Blanket Model Nerfing

Some proposals urge frontier labs to strip offensive security capabilities out of closed models entirely. Our Dark Period negative-scenario analysis estimated blanket nerfing at only 5% to 15% probability through 2028 [Estimate]. The reason is plain: the same reasoning capability that chains bugs for attackers powers automated code auditing, patch synthesis, and virtual patching for defenders. Crippling closed models while open-weight models already match mid-2026 frontier cyber performance with zero refusals [Confirmed] would disarm defenders without stopping adversaries.

Major labs are moving toward automated red-teaming safeguards (such as Anthropic's Anvil [Reported]) paired with gated, tiered access. Labs should standardize vetted defender access tiers for critical infrastructure operators, open-source maintainers, and OT vendors, bundling discovery access with automated patch and compensating-control generation [Speculation].

### 5.2 Engineer Local-First, Clean-Seam, and Offline-Capable Systems

Software, cloud, and industrial automation vendors hold the largest architectural lever on intermittent-technology survival. Commercial incentives over the past decade pushed nearly every layer of enterprise and OT tooling toward continuous cloud tethering: cloud-only identity, SaaS control planes, remote vendor tunnels, and live license check-ins.

CISA's CI Fortify hub calls out industrial automation vendors directly, warning that *"contractual and licensing issues related to server connections may stop operators from exercising for an emergency or taking needed isolation and recovery steps"* [Confirmed]. CI Fortify TTX Vignette 1 tests that exact failure mode during a telecom outage [Confirmed].

Vendors serving critical infrastructure and regulated enterprises should commit to three concrete engineering standards, and buyers should write them into procurement contracts [Speculation]:

1. **30-to-90-day offline local licensing:** Operational software, security appliances, and OT controllers must run at full safety and core-function capability for 30 to 90 days without reaching a cloud licensing server. Cached entitlements should warn administrators rather than halt physical or clinical processes.
2. **Documented telecom-loss failure states:** As CI Fortify requests [Confirmed], vendors must publish engineering documentation specifying how each component behaves when internet, cellular, DNS, or cloud control planes drop, backed by a tested local-first or fail-operational mode.
3. **Clean-seam disconnection:** Systems must allow operators to sever compromised corporate IT, SaaS, or vendor remote-access links at a defined physical or logical boundary without bricking the underlying physical or business mission.

### 5.3 Absorb S1 Chaining Pressure Upstream

If autonomous chaining makes low- and medium-severity flaws exploitable at scale, telling operators to patch 10 times faster fails mathematically [Estimate]. Vendors must absorb more load upstream through memory-safe rewrites of exposed parsers and network stacks, hardened-by-default configurations, and vendor-validated non-disruptive compensating controls (such as protocol-aware firewall signatures or virtual patches) for OT assets that cannot reboot on three-day BOD 26-04 timelines [Speculation].

### 5.4 Steelmanned Objections and Honest Limits (Lab and Vendor Layer)

- **Business-model friction:** Cloud-tethered licensing and recurring SaaS telemetry protect vendor margins. Offline licensing adds engineering cost and entitlement friction; vendors will rarely build it voluntarily until major buyers and federal procurement require it [Speculation].
- **Break-glass security risk:** Cached local credentials and offline admin consoles prevent cloud-outage lockouts but create high-value persistence targets if an attacker reaches the local network. Offline fallback paths must be hardware-backed, tightly audited, and physically controlled [Speculation].

---

## 6. Layer 4: Organizational Resilience (The Backstop)

**Core role:** When patching cannot clear the queue and upstream containment cannot guarantee uptime, surviving without IT safely is the only durable backstop [Speculation].

Organizations running essential services should turn CI Fortify's seven owner-operator questions [Confirmed] and six-step isolation path [Confirmed] into three audited operational disciplines [Speculation].

### 6.1 Discipline 1: Critical-Customer and True Tech-Dependency Mapping

Operationalize CI Fortify's opening questions (identifying critical customers who suffer sustained harm, the systems supporting them, and isolated service-delivery targets [Confirmed]). Most organizations keep an IT asset inventory; few maintain an honest **process-dependency map** showing every place technology is a single point of failure [Speculation].

- Start from the mission, not the server rack: list each essential service (safe passenger movement, emergency clinical care, potable water pressure and chlorination, payroll and vendor settlement) and trace every technical dependency underneath it.
- Hunt for hidden seams: cloud identity providers (SSO/MFA) that lock out local operators when the internet drops; cellular modems inside field controllers; cloud licensing servers; third-party clearinghouse APIs (the exact concentration Change Healthcare exposed [Reported]); and VoIP phones tied to the corporate LAN.
- Set explicit **isolated service-delivery targets**: accept upfront that isolated mode runs at reduced throughput (wider headways, manual dispatch, deferred elective care) and document the minimum safe floor.

### 6.2 Discipline 2: Minimum Viable Floor, Endurance Gates, and Offline Reconstitution

Operationalize CI Fortify's endurance and recovery questions [Confirmed]. Hospitals already engineer for grid loss with transfer switches and generator fuel reserves; rail and aviation already engineer degraded signaling modes. Cybersecurity needs the same rigor [Speculation].

- **Score every vital process against CI Fortify's exact endurance tiers:** Drill live (or via technical failover where full cutover is unsafe) and measure how long each core service can sustain isolated or manual operation: **1 Day**, **3 Days**, **1 Week**, or **1 Month+** [Confirmed, Speculation].
- **Measure physical and human bottlenecks, not just IT uptime:** CI Fortify flags **chemicals, fuel, and personnel** [Confirmed]. Add two cliffs from 2024 outages: **cash-flow burn** (Change Healthcare [Reported]) and **human error rates** under fatigue (Ascension's 36-day paper workaround [Reported]). A fallback that holds for one eight-hour shift often breaks at hour 72.
- **Build offline reconstitution kits:** CI Fortify TTX Vignette 2 warns of a silent breach where attackers overwrite firmware and configurations *before* operators switch to manual control [Confirmed]. Countering that requires immutable offline backups, printed/offline runbooks, out-of-band communications (land mobile radio or independent cellular/satellite links), and pre-staged clean firmware and hardware spares capable of rebuilding vital systems with zero external network access or vendor remote support [Confirmed, Speculation].

### 6.3 Discipline 3: Pre-Authorized Graduated Isolation and Severance Boundaries

During a fast-moving intrusion, defenders often lose the most valuable hours waiting for executive committees to approve severing IT from OT or disconnecting a compromised SaaS tenant [Speculation].

Operationalize the five-stage graduated isolation ladder from the July 2026 joint CI Fortify guidance [Confirmed]:

1. Disable remote worker access to OT environments (via intermediate jump hosts).
2. Disable on-premises remote access to OT environments.
3. Isolate all connections between non-OT (corporate IT) and OT environments.
4. Isolate lower-priority connections between peer OT environments.
5. Isolate the OT environment and vital systems completely.

Pre-approve executive authority and concrete anomaly triggers for each rung *before* an incident begins, linked directly to the incident response plan [Confirmed]. Pair every cutover with **post-isolation verification**: inspect routing tables, monitor network flows and intrusion detection sensors, and secure management zones to verify isolation is holding and no persistence remains inside the perimeter [Confirmed].

### 6.4 Steelmanned Objections and Honest Limits (Organizational Layer)

- **Throughput collapse and revenue bleed:** Modern enterprises cannot run at 100% throughput on paper or isolated controls; Change Healthcare showed more than 80% of hospitals hit immediate cash-flow shock even with workarounds [Reported]. Degraded mode protects life safety and buys recovery time; it does not erase financial pain [Speculation].
- **Unpracticed manual fallbacks create new safety hazards:** Hand-transcribed clinical orders, manual train dispatching, and paper valve logs carry real error rates. An unpracticed manual fallback can rival the cyber incident in safety risk. If it is not drilled routinely, it is not a fallback [Speculation].
- **Board and CFO resistance:** Separation points, offline spares, and live drills look like deadweight capex until an outage hits. Framing them around CI Fortify endurance tiers and multi-hazard continuity (severe weather, telecom outages, and faulty updates like CrowdStrike, not only nation-state attacks) builds a stronger business case [Confirmed, Speculation].

---

## 7. Degraded-Mode Endurance and Seam Readiness Matrix

The table below maps CI Fortify's Isolation and Recovery model across four representative sectors. Entries reflect practitioner synthesis **[Speculation]** grounded in CI Fortify doctrine **[Confirmed]** and 2024 public outage records **[Reported]**.

| Sector | Minimum Viable Floor | Primary Hidden Tech Seams | Realistic Manual / Isolated Endurance Ceiling | Offline Reconstitution Requirement | Priority CI Fortify Action |
|---|---|---|---|---|---|
| **Transit & Rail** | Safe vehicle movement at reduced headways; life-safety signaling, tunnel ventilation, emergency dispatch | Corporate IT-to-OT links; cloud-tethered fare/CAD/AVL backends; cellular telemetry; SSO/MFA blocking local consoles | **1 to 3 days** on manual dispatch before fatigue and scheduling drift force cuts; **1 week+** if vital OT runs isolated on local control | Offline golden firmware images for wayside/control gear; local radio comms; printed emergency procedures; spare PLC/controller stock | Pre-authorized IT-to-OT severance switches; tested graduated isolation ladder; local-first dispatch fallback |
| **Healthcare** | Emergency triage, trauma, ICU life support, safe medication administration, basic lab/pharmacy verification | Cloud EHR and ordering portals; third-party claims/clearinghouse SaaS; VoIP phones; connected infusion/imaging devices | **1 to 3 days** before paper-order errors and diversion load spike; **1 to 4 weeks** only with heavy staffing surge and cash reserves (Ascension: 36 days) | Offline downtime kits (printed forms, local read-only patient/med snapshots); out-of-band radio/runners; clean workstation rebuild images | Map third-party SaaS and clearinghouse failure modes; drill downtime-to-recovery reconciliation; require offline device operation |
| **Water & Power Utilities** | Safe physical generation/distribution, pressure and chemical treatment within safety limits, protective relaying | Vendor remote-maintenance tunnels; cellular/leased-line SCADA backhaul; cloud licensing on HMI/historians; automated chemical/fuel resupply | **3 days to 1 week** on manual/local SCADA; constrained rapidly by physical **chemicals, fuel, and shift staffing** (CI Fortify bottlenecks) | Air-gapped PLC/RTU logic backups and clean spares (defeating firmware overwrites); manual valve/breaker procedures; out-of-band field radio | Physical separation points / data diodes at IT-OT boundary; 30-90 day offline HMI licensing; physical supply-chain buffer checks |
| **Enterprise Corporate** | Payroll, treasury/liquidity disbursement, customer-safety obligations, legal/regulatory reporting, core fulfillment | Cloud IdP (SSO/MFA) single point of failure; SaaS ERP/CRM/ticketing; endpoint security agents (CrowdStrike lesson); VoIP and cloud email | **1 to 3 days** before revenue, billing, and supply-chain queues stall; **1 to 2 weeks** only for stripped-down cash and executive continuity | Independent out-of-band executive comms; offline golden recovery media and encryption recovery keys; tested alternate payment rails | Hardware-backed break-glass offline admin recovery; pre-staged endpoint recovery playbooks; map critical SaaS concentration |

---

## 8. Honest Constraints: What This Agenda Does Not Claim

To hold up under scrutiny from CISOs, AI researchers, and policymakers, this agenda states four explicit boundaries:

1. **Not "ditch technology."** Modern transit, healthcare, energy, and finance cannot run at modern scale on 1985 paper processes. The goal is **engineered graceful degradation**: designing systems so losing connectivity means slower, bounded, *safe* operations instead of sudden collapse [Speculation].
2. **Not permanent AI containment.** Open-weight parity (`Kimi K3.1 Pro` matching `Claude Mythos 5` with zero refusals [Confirmed]) and legal limits on model export controls [Confirmed] rule out a permanent moat. Federal and lab access controls buy a **3-to-6-month defensive lead time** while defender capacity and upstream hardening catch up [Estimate, Speculation].
3. **Not a competing framework to CISA CI Fortify.** Operators have enough frameworks. This agenda adopts CI Fortify's Isolation and Recovery pillars verbatim [Confirmed] and adds peacetime AI-era urgency plus the multi-level execution support needed to make it achievable [Speculation].
4. **Endurance is finite.** Every manual or isolated fallback hits a cliff: chemical or fuel exhaustion, staff fatigue, cash-flow depletion, or rising error rates. The strategic goal is straightforward: push organizational endurance past the realistic recovery window while federal, state, and vendor actions compress that window [Speculation].

---

## 9. Closing

Most security programs still run on one mental model: keep the perimeter intact, patch fast, and assume the network stays up. The 2026 vulnerability and AI-evaluation data tells us that model is no longer enough on its own.

We do not need panic, and we do not need new doctrine from scratch. CISA's CI Fortify already gave critical infrastructure a plain, practical blueprint for isolation and recovery. What is missing is the honesty to treat intermittent technology as a peacetime operating condition, and the collective will across federal agencies, states, frontier labs, vendors, and asset owners to fund and engineer the seams that make isolation survivable.

Start with one concrete step inside your own organization: pick your single most critical service, trace every hidden IT, identity, cloud, and vendor dependency underneath it, and run an honest test against CI Fortify's endurance clock (one day, three days, one week, one month). Find out where your real cliff sits while you still have time to move it.

I know calling for coordinated action across government, vendors, and operators is a hopeful take, especially when budgets are tight and commercial incentives push toward deeper cloud lock-in. Still, the history of safety engineering in aviation, healthcare, and rail shows that industries do build fail-operational seams once they stop treating failure as unthinkable. Keeping essential services running when technology blinks is a solvable engineering problem, if we start building for it before the next 36-day outage forces the lesson.

---

## References

All URLs verified and accessed December 2026.

1. NIST NVD CVE API 2.0 (monthly CVE publication counts through December 3, 2026). https://services.nvd.nist.gov/rest/json/cves/2.0 [Confirmed]
2. CISA Known Exploited Vulnerabilities (KEV) Catalog (JSON feed, catalogVersion 2026.12.03). https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json [Confirmed]
3. CISA Binding Operational Directive (BOD) 26-04, "Prioritizing Security Updates Based on Risk," June 10, 2026. https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk [Confirmed]
4. Verizon, *2026 Data Breach Investigations Report (DBIR)*, May 2026. https://www.verizon.com/business/resources/Te26/reports/2026-dbir-data-breach-investigations-report.pdf [Reported]
5. UK AI Security Institute (AISI), "GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date," December 1, 2026. https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date [Confirmed]
6. UK National Cyber Security Centre (NCSC), Peter Haigh, "A major step change in AI's offensive cyber capability demands a response," December 1, 2026. https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response [Confirmed]
7. UK AI Security Institute (AISI), "Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges," December 8, 2026. https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges [Confirmed]
8. Epoch AI, Luke Emberson, "Open-weight models lag state-of-the-art by around 3 months on average," October 30, 2025. https://epoch.ai/data-insights/open-weights-vs-closed-weights-models [Confirmed]
9. OpenAI (Eric Wallace, Olivia Watkins, et al.), "Estimating Worst-Case Frontier Risks of Open-Weight LLMs," August 13, 2025. https://arxiv.org/html/2508.03153 [Confirmed]
10. Tech Against Terrorism (CT-AI Benchmark), "What is abliteration? Open-weight AI with its guardrails removed," 2026. https://www.ct-ai.org/abliteration [Confirmed]
11. Center for Security and Emerging Technology (CSET), Micah Musser, "Legal Limitations on the Use of Export Controls for AI Models," December 2026. https://cset.georgetown.edu/publication/legal-limitations-on-the-use-of-export-controls-for-ai-models/ [Confirmed]
12. DARPA, "AI Cyber Challenge marks pivotal inflection point for cyber defense," August 8, 2025. https://www.darpa.mil/news/2025/aixcc-results [Confirmed]
13. Anthropic Safeguards Team (Nate Rahn, Nicholas Carlini, et al.), "Strengthening our safeguards with frontier automated red-teaming," November 12, 2026. https://safeguards.anthropic.com/2026/automated-red-teaming/ [Reported]
14. CISA, "CI Fortify: Strengthening Resilience Across Critical Infrastructure" (Hub and May 5, 2026 Launch). https://www.cisa.gov/topics/industrial-control-systems/ci-fortify [Confirmed]
15. CISA, ASD ACSC, FBI, and international partners, "CI Fortify – Advice for Isolating Vital Systems," July 28, 2026. https://www.cisa.gov/resources-tools/resources/ci-fortify-advice-isolating-vital-systems [Confirmed]
16. CISA National Cyber Exercise Program, "CISA Tabletop Exercise Package: Isolation & Recovery – CI Fortify (Situation Manual)," September 2026. https://www.cisa.gov/sites/default/files/2026-09/CISA_Tabletop_Exercise_Package_Isolation_Recovery_CI_Fortify.pdf [Confirmed]
17. NIST SP 800-160 Vol. 2 Rev. 1, *Developing Cyber-Resilient Systems: A Systems Security Engineering Approach*, December 2021. https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final [Confirmed]
18. CISA, "National Security Memorandum on Critical Infrastructure Security and Resilience (NSM-22)," April 30, 2024. https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/national-security-memorandum-critical-infrastructure-security-and-resilience [Confirmed]
19. American Hospital Association (AHA), "AHA survey: Change Healthcare cyberattack having significant disruptions on patient care, hospitals' finances," March 15, 2024. https://www.aha.org/news/news/2024-03-15-aha-survey-change-healthcare-cyberattack-having-significant-disruptions-patient-care-hospitals-finances [Reported]
20. Healthcare Dive, Emily Olsen, "By the numbers: The impact of the Ascension cyberattack," June 17, 2024. https://www.healthcaredive.com/news/ascension-cyberattack-impact-ehr-pharmacy-ambulance-diversion/719139/ [Reported]
21. Microsoft Official Blog, "Helping our customers through the CrowdStrike outage," July 20, 2024. https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/ [Reported]
