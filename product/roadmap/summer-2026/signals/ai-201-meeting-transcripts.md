# AI-201 / ENG-79199 — Meeting Transcripts (Lalit's epic)

**Aha:** `AI-201` (Tier A: Revenue Creator) · **Jira:** ENG-79199 (Draft, P2, no sprint pull)
**Owner:** Lalit (PM) · Nellie (sponsor) · Cross-pod: AI + Meetings (Varnica) + App Platform (JB) + Integrations (Rinku)
**Composite score:** 29 (proposed 9/6/9/10 −5)
**Bucket:** P0

## Signals

> **2026-06-30 backfill** — 10 entries below (2026-06-10 → 06-30) reconstructed from Zoom AI-summaries to close the June 9–30 gap (ledger was last touched 2026-06-08). Two sessions left no recorded assets and are flagged inline as gaps: "Meeting Transcript - AI sync" (6/9) and "Story pointing ENG-82387" (6/16).

### 2026-06-30 — Implementation kicked off; full task-level timeline (dev-complete ~Aug 10); extensible DB schema; debrief → monthly
**Source:** Zoom — "Estimations | Meeting Transcript" 2026-06-30 (UUID 2B037EA4-56C3-477C-942A-0C8240FA88AC) + "AI Projects Debrief" 2026-06-30 (UUID A63F8BF8-843E-4537-9428-94DC600BC48A). AI summaries digested.
**Type:** planning + scope-decision + status
**Owner-impact:** Lalit, Sagar, Hemant, Anuj, Danish, Tanveer, Nellie/Maher

Design is aligned across all three pods and the project moved **POC → implementation** (Hemant + Sagar on DB schema). First concrete task-level plan sequences dev work **July 1 → ~Aug 10** (≈5-day buffer before the Aug 15 pre-prod date); no major blockers, several inter-team dependencies. DB schema built **extensible** — Zoom-only source now, but must absorb Teams/Slack/Jira/free-text without rework (matches Lalit's stated Phase-2 order: Teams → Slack → Jira). In-house inbound webhook confirmed (Okan's spike found no viable OSS; ingests provider events → Kafka). Recap refresh is **per-instance** (not unified); old summary + new recap coexist behind an **org-level enablement flag**; email/push notification kept as a task but **explicitly not release-blocking** (needs an LLM-Engine notification spike). GPT-5 used as LLM judge in POC eval. Maher approved dropping the AI Projects Debrief to **monthly** — leadership reads the project as stable. **Lalit's most time-sensitive blocker:** deliver finalized **recap/prep key fields** to Sagar — his prompt engineering can't start (July 2) without them. Same-day infra gaps: S3 bucket Terraform (Anuj→Emerson), EDA-event DB schema (Anuj+Hiten); Hiten's frontend estimates still outstanding.

**Implication for ranking:** On track for Aug 29 / pre-prod Aug 15; risk shifted from scope to schedule-compression on Lalit-owned inputs + infra setup.

### 2026-06-29 — Transcripts execution-ready; OPEN-D11 substrate resolved (direct LM inference server, Gemma 4 by Aug 10, 64K ctx); MCP V2 goals contract
**Source:** Zoom — "Lalit / Nellie 1:1" 2026-06-29 (UUID 25E15DB1-1035-4CA7-A37F-927A4D62ADFD) + "Rec. Architecture Sync-up" 2026-06-29 (UUID CDD007A8-BB42-489F-8DC7-021FD16F8CF9) + "Goals and MCP" 2026-06-29 (UUID D637A051-8F78-45DF-B4C4-47F595B5C8D7). AI summaries digested.
**Type:** scope-decision + architecture
**Owner-impact:** Lalit, Nellie, Sagar, Hemant, Emerson, Varnica

(1) Nellie confirmed the **transcripts track is execution-ready** — designs mostly complete; next gates = Lalit reviews the sprint plan with her, then Sagar + Hemant present spike findings to the full team and run story refinement. (2) **OPEN-D11 inference substrate resolved for MVP** → **direct LM inference server endpoint** (LM Proxy can't yet do structured/function calling via LangChain), **Gemma 4 replacing Llama in production by ~Aug 10**, **64K-token context** default (≈1hr meeting per Hemant's POC). Embeddings/skill-graph move to a future-evolution role (mentor matching SQL-first, embeddings later) — the Sagar/Pankaj/Aryan embedding track now has a downstream home rather than gating MVP. (3) **MCP V2 goals contract** (backend under the Meetings "Create Goal" / goal-recommendation cards): four tools — `list goals`, `update goal`, `goals get settings`, `create goal`; no bulk; Tier-1 default. **PATCH-at-service-layer is the critical outstanding backend task (Emerson) and gates `update goal`** (detail in [[mcp-internal]]). Nellie also steered Lalit toward a new Slackbot/MCP connector + a notifications-batching design (see [[mcp-internal]]); Custom Roles on hold pending Alex's return.

**Implication for ranking:** The long-open substrate question (OPEN-D11) is now a known MVP path — materially de-risks the AI pipeline. Meetings goal-card flow inherits a dependency on MCP V2 + the PATCH gap.

### 2026-06-25 — AI surface design finalized: 5 meeting-state tags, recap + prep-brief content schema, "AI Suggested" header removed, Figma = source of truth
**Source:** Zoom — "Meetings" 2026-06-25 (UUID 451648E8-6B95-41DF-B999-1C68BBCC3942). AI summary digested.
**Type:** scope-decision + ux
**Owner-impact:** Lalit, Harshini, Varnica, eng

Core AI surface locked. **Five meeting-state tags** (only one shown per meeting at a time): *AI Prep Ready* · *Upload Transcript to Update AI Insights* (non-Zoom only) · *Processing* (simplified from "Processing Transcript") · *AI Updates Available – Reload* · *AI Updated*. **Recap schema:** Summary → Blockers (max 3) → What Happened (decided / agreed / open risks) → Follow-ups (max 5); outcome caps scale by duration (≤30min = 3 pts, 30–60min = 5 pts). **Prep-brief schema:** ARC Synthesis (1–2 plain sentences, no title) → Attention Flags (unlabeled bullets) → Goal Signals (unlabeled bullets); AI logo only on individual line items. **"AI Suggested" header block removed** (redundant with per-item logos). Past meetings drop the "Completed" tag and the "Meeting Recap [date]" label. Uploaded transcripts shown read-only. **Workflow ruling: Claude for flows/prototypes; Figma is source of truth for styling/spacing/dev handoff** (to prevent the component-mismatch rework seen on a prior feature). Goals form will eventually load inline platform-wide; redirect is the stopgap pending the dev spike. **Lalit owes:** review + confirm the documented tag-state matrix (upcoming vs past).

**Implication for ranking:** Design risk for the Meetings surface largely retired; remaining open = goal inline-vs-redirect.

### 2026-06-23 — Integration sidebar consolidation; transcript contract extended through July
**Source:** Zoom — "Meetings AI" 2026-06-23 (UUID 95BEC3FA-BC62-40E0-999B-CEA13EBDCD3B) + "Lalit / Nellie 1:1" 2026-06-23 (UUID 2FE3D86A-5DAB-43F0-A571-C311C71D3950). ("PDP: AI Recommendation sync" same day → routed to [[ai-203-adaptive-learning]].) AI summaries digested.
**Type:** ux-decision + scope + stakeholder-position
**Owner-impact:** Lalit, Harshini, Varnica, Anuj, Nellie

Meetings connection UX: a **single consolidated integration sidebar** replaces the calendar-only pattern, categorized (Calendar: Google/Outlook; Meetings: Zoom, future Teams). **Banner-suppression is category-based** — hides when ≥1 app per category is connected (Lalit's cluster logic). Redundant right-side nudge removed; top + in-meeting banners retained for now. Zoom auth = internal Betterworks consent screen → Zoom admin-level authorization (no user-level OAuth). Open: whether Google Calendar also needs a pre-auth consent screen (Varnica → Anuj); goal inline-creation vs redirect (dev spike — Anuj is shared eng lead for Goals + Meetings goals logic). From the Nellie 1:1: **meeting-transcript contract confirmed through July** (scope continuity).

**Implication for ranking:** Connection/onboarding flow defined; some dev migration of the existing Google Calendar approach required.

### 2026-06-19 — Transcripts named first use case for the new event-based integration platform; end-of-June technical freeze
**Source:** Zoom — "PDP - Integrations LMS work discussion" 2026-06-19 (UUID EAF87C52-0810-44CC-8448-E36D6B560867). AI summary digested. (Cross-posted to [[ai-203-adaptive-learning]].)
**Type:** architecture + cross-team dependency
**Owner-impact:** Lalit, Pankaj, Nitish, Danish, Okan, Jason Sites, Rinku

Strategic direction: a **decoupled, event-based integration platform** where internal modules no longer know about specific third-party sources. Nitish recommended **validating the new architecture on meeting transcripts FIRST** (LMS integrations treated as tech debt to migrate later) — giving transcripts a foothold in the platform redesign. Danish/Okan's inbound-webhook spike is now a **named dual-use dependency** for the PDP/LMS team too → bandwidth-contention risk on Danish. **All technical decisions/protocols/contracts to be frozen by end of June 2026** to protect August delivery — making Lalit's attendance at Jason Sites' Monday 9:30 technical meeting time-critical. Cross-functional team formed (Pankaj, Nitish, Goals/Emerson, AI, SDET, Okan/Danish).

**Implication for ranking:** Raises shared-infra coupling between transcripts and PDP/LMS — coordination + the EOJ freeze are the near-term risks.

### 2026-06-18 — AI module enable/disable control surface has gating bugs (admin-trust risk pre-GA)
**Source:** Zoom — "AI tickets for AI module enable/disable" 2026-06-18 (UUID B6AAFE92-CCB9-4A30-ADA8-48B09ABA0B67). AI summary digested.
**Type:** risk + scope-decision
**Owner-impact:** Lalit, Nellie, Eden (UI team), Tejas

Triage surfaced a real gating risk: **disabling a module (e.g. Goals) does not reliably suppress its AI feature flags**, and saving system-admin settings can restore AI flags even when the module is off — directly relevant to how admin orgs gate the transcripts/AI features before GA. 1:1 settings are dependency-linked to the meeting-summary feature (disable needs a page reload; proposed auto-reload on save). Action-button-visibility bug (hidden during impersonation) reclassified as a global-component issue → **Eden's UI team**, not AI. Operational note: org hit its **Claude monthly usage cap on 6/18** (ChatGPT interim fallback). **Lalit owes:** clean up the ticket doc (proposed solutions + AI-vs-other-pod ownership split), share with Nellie; log the visibility bug to Eden; add AC to Tejas's ticket.

**Implication for ranking:** Module-gating reliability is a GA-blocking quality item for any AI feature shipping behind org enablement.

### 2026-06-16 — Project-plan alignment: admin OAuth + consent-based per-participant processing locked; scale targets; sync daily scrum; POC complete
**Source:** Zoom — "Project Plan | Meeting Transcript" 2026-06-16 (UUID 0501939E-0758-4A0C-9B8F-4D130A12F5CF) + "AI Projects Debrief" 2026-06-16 (UUID DB2BD344-0701-46C2-9C86-D48F689CB172). **GAP:** "Story pointing for Meetings transcripts ENG-82387" 2026-06-16 (UUID 9B91A12D-…) had **NO recorded assets** — recover point estimates/sequencing from Jira/attendees. AI summaries digested.
**Type:** scope-decision + architecture + planning
**Owner-impact:** Lalit, Anuj, Danish, Sagar, Hemant, Harshini, Tanveer

Primary architecture/UX alignment. **Locked:** OAuth is **admin-level, one-time per org** (users give in-app consent only — no per-user Zoom redirect); **consent-based per-participant processing** — if A consents and B doesn't, only A's transcript is processed, B sees nothing until consent, **future meetings only** (no retroactive); consent flag travels in the Meetings→AI payload; AI emits **two suggestion types (create / update-close)** with entity IDs for UI grouping; for MVP the AI fetches goals directly from the Goals microservice by participant ID; manual paste/upload supported when Zoom isn't connected (validated → S3 by Meeting Service); a third **"AI Transcript" tab** (name kept per Sriram). **Scale estimate:** ~1,600 concurrent participants / ~400 simultaneous transcripts at peak → single inference server insufficient, horizontal scaling (HPA) needed. **Process change:** async scrum dropped → synchronous **daily 15-min scrum at 12pm IST**. **Open:** webhook routing — single Betterworks-wide URL (via account_id) vs per-org URL (Pankaj + Danish offline); whether Zoom Marketplace approval is required for prod GA (Anuj). From the debrief: **POC complete and successful** (data extraction + source citation + timestamps validated); story-pointing ~half done; Lalit framed a ~**6–8 week runway**; the Meetings API hands the AI team an **S3 link** (Meetings pod owns transcript-storage infra, keeping AI infra scope lean).

**Implication for ranking:** Major scope/architecture de-risking; admin-OAuth + consent model are now firm PRD constraints.

### 2026-06-15 — Nellie 1:1: backlog hygiene + risk flags (Docebo at risk, TechWolf licensing, embeddings status)
**Source:** Zoom — "Lalit / Nellie 1:1" 2026-06-15 (UUID DECC97E4-936E-4C28-835E-0E1341569187). AI summary digested.
**Type:** stakeholder-position + risk
**Owner-impact:** Lalit, Nellie, Rinku, Danish

Broad backlog + cross-team hygiene review. Risk flags: **Docebo integration at risk** (dependency issues — Lalit to assess feasibility with Rinku before committing); **TechWolf taxonomy/licensing** (Lightcast vs TechWolf) unresolved, gates Phase-2 Kafka/webhook work (follow up Ocon); **embeddings work needs a status follow-up** (Ulama→Gemma migration done). Process steers: leverage **Prasanna** (delivery manager, underutilized) for standup facilitation/process; a **QA-rigor gap** across pods (JB's pod weaker than AI side) that Nellie will raise with Cheryl. Reinforced standing expectation: Lalit owns ticket-level hygiene + cross-team follow-up proactively.

**Implication for ranking:** No scope change; Docebo + TechWolf are watch-items that could affect Phase-2 integration sequencing.

### 2026-06-11 — Design review: Phase-1 scope cuts (due dates, AI notes) + two-layer consent + async processing pattern
**Source:** Zoom — "Meetings AI" 2026-06-11 (UUID 63FE0187-3DBD-4164-80D1-1E00621BF377). **GAP:** "Meeting Transcript - AI sync" 2026-06-09 (UUID E4E45AEA-…) had **NO recorded assets**. AI summary digested.
**Type:** scope-decision + ux
**Owner-impact:** Lalit, Harshini, Varnica, Anuj

Design review (Harshini/Varnica/Lalit). **Scope cuts:** action-item **due dates removed from MVP** (admin-config complexity); **AI-generated notes deferred**; Recognition + Feedback kept in Figma for visibility but **out of Phase-1 scope** (goals flow only). **Flows:** "Create Goal" from an AI suggestion → redirect to Goals page with pre-filled attributes; "Update Goal" → open goal form with AI hints (not auto-applied); after creation the goal reference is added to action items but needs a **page reload** (no real-time update). **Consent:** two-layer model confirmed — Betterworks disclaimer screen, then Zoom OAuth redirect. **Processing UX:** ~**5–10 min async**, status states "Add transcript…" → "Insight generation in progress" → "Updates available" (reload). Open: dismiss = modal vs toast (Lalit); pre-fill vs hint feasibility in MVP (Varnica/Anuj); event-based callback on goal-save to refresh the recommendations queue (POC ticket to be created).

**Implication for ranking:** Trims MVP surface (due dates, AI notes out) and firms the consent + async-processing patterns.

### 2026-06-10 — Refinement (epic-7 story review) + Nellie 1:1 scope-setting (summer/winter split; MeetingsPod owns ingestion; epic rename; Phase-2 → separate Aha)
**Source:** Zoom — "Meeting Transcripts - Refinement" 2026-06-10 (UUID B47492F3-960B-4616-BCD3-114A9520E312) + "Lalit / Nellie 1:1" 2026-06-10 (UUID 5D3A03B3-E5FD-47FA-9CB7-0789CE160969). AI summaries digested.
**Type:** scope-decision + planning
**Owner-impact:** Lalit, Nellie, Danish, Anuj, Sagar, Hemant

**Refinement** walked the epic-7 stories pod-by-pod toward one signed-off I/O contract before implementation. Decisions: AI brief generation runs as a **daily batch 12–24h before upcoming meetings** (+ manual refresh); **speaker identity resolution target 90–95% accuracy**, matched on email + employee ID, handled at the **Meetings-service level (not Integrations)**; **meeting exclusions owned by Meetings service**; admin-level Zoom enablement spans org settings + a third-party integration page; event-driven (vs static-endpoint) integration preferred for scalability; Anuj to share an S3 sample-transcript bucket with folder/naming conventions. **Nellie 1:1 (scope-setting):** locked the **summer/winter split** — Summer = Zoom + manual only (**Teams explicitly out**); **Phase-2 signal extraction (goals/recognition/skills) must become its own Aha feature for Winter**, with Confluence updated to show the split. Feedback: **rename the parent epic** (don't imply "AI pipeline only"); decompose coarse stories before refinement; whole AI team (incl. JZ) joins refinement (no Hemant/Sagar silo). Speaker-resolution + user-revoke stories move to MeetingsPod. Lalit to set up a shared Google Drive of sample 1:1 transcripts for Hemant's POC.

**Implication for ranking:** First firm summer-vs-winter scope boundary + ownership model; creates new standing PM obligations (epic rename, Phase-2 Aha epic, Confluence split, story decomposition).

### 2026-05-07 — Hard date: May 31 Rainforest live for ENG-79199
**Source:** Daily meeting extract — Lalit/Cheryl 1:1 prep
**Type:** commitment
**Owner-impact:** Lalit, Nellie, AI engineering

CPTO Cheryl Johnson 1:1 prep states "ENG-79199 May 31 Rainforest target" as the headline status item, with a clear ask on engineer allocation and escalation path. This is significantly earlier than Summer 2026 code-ready (Aug 28).

**Implication for ranking:** AI-201 has a hard internal date 12 weeks before release code-ready. Sprint pull needs to happen now — current state is Draft / 0 sprint items.

### 2026-05-13 — Tentative decision: native Zoom is the v1 path (Lalit, pending refinement)
**Source:** Lalit session 2026-05-13
**Type:** scope-decision (tentative)
**Owner-impact:** Lalit, Danish, Sriram, AI engineering

Aligning with Nellie's stated preference. Recall.ai POC findings stay as reference; v1 architecture will pursue native Zoom API integration. **Final lock in refinement call** — keep open until then.

**Implication for ranking:** AI-201 effort estimate stays at 5 (native is more work than Recall bot). Architecture walkthrough output with Jay-Z will solidify.

### 2026-04-28 — Nellie prefers native Zoom API over Recall.ai bot approach
**Source:** [Slack #temp-meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/) — Nellie LeMonier
**Type:** scope-decision (contested)
**Owner-impact:** Lalit, Danish, Sriram CS, App Platform

> "recall.ai may get us there faster... but I believe a bot-like integration where every meeting attendee needs to install a bot... isn't optimal. Imagine when we support integrating all your meeting transcripts, we then have a meeting with 6 people and 6 bots. I think a native Zoom API integration is the way to go."

Recall.ai POC (ENG-78337) is Done, but Nellie's stated preference is native. Sriram CS subsequently said Recall is acceptable for v1 ("they store transcript data, not a pass-through... okay for first version"). **Unresolved tension.**

**Implication for ranking:** Architecture path materially changes effort and timeline. Worth a forcing decision before refinement.

### 2026-04-29 — Sriram CS: transcripts should consume Betterworks MCP server for action-taking
**Source:** [Slack #temp-meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/) — Sriram CS
**Type:** scope-decision (proposed)
**Owner-impact:** Lalit, JB, AI team

> "Action items from the transcript must result in actions that can be taken in our app, like creating goals, filling out conversations, updating skills, etc. We must consider using our Betterworks MCP server to achieve this... build this as foundational architecture for any future two-way integration."

MCP Internal is now live (rolled out 2026-05-06 across all four envs). This proposal couples AI-201 to MCP for write-back rather than direct API calls.

**Implication for ranking:** Scope expansion vs. v1 simplification. Either accept (effort goes up, defensibility goes up) or defer to v2.

### 2026-05-12 — Design scope still unclear; two prototype directions in play
**Source:** Group DM (Sarah Brose, Nataliya, Paul, Austine, Nellie, Lalit)
**Type:** open-question
**Owner-impact:** Lalit, Sarah Brose (Design Lead), Austine

Sarah Brose: "originally the goal was to provide direction to Austine for click-through prototype by end of week, but after discussion I'm still unclear on requirements and scope." Nataliya counter: wants "directional mocks that rethink interaction patterns and incorporate AI-driven suggestions powered by meeting transcripts." Two paths: auto-ingested transcripts vs. manually pasted.

**Implication for ranking:** Design is a critical-path dependency; ambiguity here directly threatens May 31 Rainforest date.

### 2026-04-28 — Competitive pressure: Lattice AI Meeting Agent (shipped early 2026)
**Source:** Confluence — Zoom/Teams Feature Documentation
**Type:** competitive
**Owner-impact:** Sales, Marketing, Lalit

Lattice's AI Meeting Agent auto-joins 1:1s via bot — direct competitor. Our defensibility is depth of integration with performance/skills/feedback signals, not just transcript capture.

**Implication for ranking:** Strengthens market-differentiation score; supports P0 placement.

### 2026-05-07 — Architecture walkthrough held (Nellie + JB + Lalit, 32 min)
**Source:** Daily meeting extract — 2026-05-07
**Type:** scope-decision
**Owner-impact:** Lalit

Action: Lalit to book session with Jay-Z (Jason Zhang) to walk through LLM/AI service architecture diagrams by May 9. Jay-Z has dedicated diagrams.

**Implication for ranking:** Foundation for v1 architecture pick (native vs. Recall, MCP-coupled vs. direct).

### 2026-05-14 — slack
- **Who:** Sriram CS
- **Where:** #temp-meeting-transcript-integration
- **Summary:** Organized cross-pod alignment call (10:30 PM IST, post-all-hands); asked Rinku and Tanveer to join; flagged unresolved delivery-manager question (Rinku or Tanveer?), with Anuj Pancholi as primary tech lead for Zoom native integration.

### 2026-05-14 — slack
- **Who:** Sriram CS
- **Where:** #temp-meeting-transcript-integration
- **Summary:** Proposed call agenda: (1) ownership & high-level project plan across 3 teams, (2) requirements walkthrough with Nellie and Lalit, (3) Anuj to walk through Zoom native integration challenges.

### 2026-05-14 — slack
- **Who:** Nellie LeMonier
- **Where:** #temp-meeting-transcript-integration
- **Summary:** Shared Confluence doc for Zoom/Teams Transcripts Feature Documentation (https://betterworks.atlassian.net/wiki/spaces/PMD/pages/4247257097/) for team transparency.

### 2026-05-14 — slack
- **Who:** Nellie LeMonier
- **Where:** #temp-meeting-transcript-integration
- **Summary:** Confirmed project kickoff readiness; acknowledged Lalit's requirements deep dive and that 3 pods (Meetings, Integration, AI) all need to collaborate.

### 2026-05-15 — slack
- **Who:** Slack system (channel admin)
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1778824551570539)
- **Summary:** Channel renamed from #temp-meeting-transcript-integration to #meeting-transcript-integration, signaling transition from POC/temp to active-project status.

### 2026-05-15 — slack
- **Who:** Lalit Maharana
- **Where:** [Group DM — Paul Agustin, Sarah Brose, Austine Joy, Nataliya Kolb, Nellie LeMonier](https://betterworks.slack.com/archives/C0B2ZDJ5K2R/p1778786930112609)
- **Summary:** Lalit articulated manager + employee personas for the feature, defining 5 core use cases: pre-meeting cross-session prep, post-meeting auto-capture (action items + agenda chips), open-item carry-forward, cross-1:1 pattern/coaching analysis, and AI-sourcing transparency ("Why-this" deep-link panel); also noted Paul's data showing users prep agendas but under-document post-meeting actions.

### 2026-05-18 — slack
- **Who:** Sriram CS
- **Where:** [#pod-meetings](https://betterworks.slack.com/archives/C035AAZ5P6H/p1779100845297159)
- **Summary:** Asked Anuj Pancholi to discuss the meeting transcript feature design with Lalit and the designer (Sarah/Austine), signalling active cross-pod coordination on design handoff.

### 2026-05-19 — slack
- **Who:** Nellie LeMonier
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1779137966414569)
- **Summary:** Proposed using Zoom's MCP server to ingest per-user transcripts as an alternative to vendors like Unified.to, citing a successful personal proof-of-concept via Claude → Zoom MCP (filtered by day/meeting name, extracted action items and summary).

### 2026-05-19 — slack
- **Who:** Sriram CS
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1779192068406249)
- **Summary:** Pinged Anuj Pancholi and Danish Sharma to review and comment on Nellie's Zoom MCP proposal.

### 2026-05-19 — slack
- **Who:** Danish Sharma
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1779195019575879)
- **Summary:** Rejected Zoom MCP as the ingestion mechanism — product requires multi-user background fetching with persistent token management, webhook listeners, and job queues that MCP cannot provide; reframed the architectural decision as direct provider APIs vs. Unified.to, not MCP vs. either.

### 2026-05-20 — slack
- **Who:** Nataliya Kolb
- **Where:** [Group DM — Paul Agustin, Sarah Brose, Austine Joy, Nataliya Kolb, Nellie LeMonier, Lalit](https://betterworks.slack.com/archives/C0B2ZDJ5K2R/p1779221811906849?thread_ts=1779221811.906849&cid=C0B2ZDJ5K2R)
- **Summary:** Sales/CS request to (1) manually add transcript notes from Zoom or Gong calls, and (2) create retroactive historical 1:1 records for meetings that happened outside Betterworks (e.g., Slack huddles, ad hoc calls).

### 2026-05-20 — slack
- **Who:** Austine Joy
- **Where:** [Group DM — Paul Agustin, Sarah Brose, Austine Joy, Nataliya Kolb, Nellie LeMonier, Lalit](https://betterworks.slack.com/archives/C0B2ZDJ5K2R/p1779271731147669?thread_ts=1779221811.906849&cid=C0B2ZDJ5K2R)
- **Summary:** Confirmed manual transcript input will be added to v1; Meetings engineering team completed a refinement call and will begin development soon.

### 2026-05-22 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread — subject "Meeting assets for Meetings Transcript - Daily Catchup are ready!" (thread 19e4ad7896a8efc7)
- **Summary:** Zoom delivered meeting recap for the daily ENG-79199 sync; recap notes the session focused on synchronizing progress and addressing blocking issues on a story.

### 2026-05-25 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Lalit Maharana / Varnika Garg](https://betterworks.slack.com/archives/D0B2L15AY2W/p1779679800158759)
- **Summary:** Lalit DM'd Varnika Garg to (1) request help pulling Metabase usage data for shared notes, private notes, rollover action/agenda items, and admin-edited items, and (2) sync on the meetings transcript story progress.

### 2026-05-25 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1779714397168189)
- **Summary:** Raised Zoom account registration blocker — Betterworks emails cannot register new Zoom accounts; proposed creating Gmail IDs as a workaround to enable testing; awaiting confirmation from Pankaj and Danish.

### 2026-05-25 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1779716713396459)
- **Summary:** Shared Google Sheets with prodUS and prodEU anon DB stats on meeting instances, providing token-processing baseline data for the AI team.

### 2026-05-25 — slack
- **Who:** Hemant Kumar
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1779724016268189)
- **Summary:** Shared documentation on how Goal Assist fetches data from three nextgen services (Goals, Feedback, Conversations) and persists it into dsml.llm_user_prompts, with direct code links (file paths and line numbers) in the llm-engine repo.

### 2026-05-25 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread — subject "Meeting assets for Meetings Transcript - Daily Catchup are ready!" (thread 19e5f61e7907f269)
- **Summary:** Zoom AI recap of May 25 daily catchup; key decisions: Zoom API lacks per-speaker IDs so a bot (Fireflies/Recall) is required for attribution; Unified excluded as pass-through only; baseline data scope set at 1 year; Prasanna flagged accuracy risk (wrong speaker ID → wrong goal assignment). Actions: Anuj to share token stats, Hemant to share DB docs, Pankaj to share sample transcript, Danish to evaluate Recall/Unified.

### 2026-05-26 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread — subject "Meeting assets for Lalit / Nellie 1:1 are ready!" (thread 19e647c275e41cbb)
- **Summary:** Zoom AI recap of May 26 Lalit/Nellie 1:1; Lalit presented 49 categorized AHA tickets for meetings/transcripts features consolidated into 15–18 ranked stories; Nellie shared Gong customer research on manager pain points; AI story and Zoom integration confirmed as critical-path MVP items; agreed Lalit will align with Varnika (meetings pod PM) to avoid overlap and co-create roadmap.

### 2026-05-26 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19e648f0ec161e83 — "Meeting assets for Meetings Transcript - Daily Catchup are ready!"
- **Summary:** Daily ENG-79199 catchup focused on discussing implementation of an AI system to generate user recommendations from meeting transcripts.

### 2026-05-27 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1779866939205349)
- **Summary:** Shared WIP Confluence PRD for AI Processing Pipeline for Meeting Transcripts Phase 1 (Zoom as source, meeting items + goals nudges) with the channel for team visibility.

### 2026-05-27 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Harshini Vijay](https://betterworks.slack.com/archives/D0B58DS1W1K/p1779867082596929)
- **Summary:** Shared Confluence PRD link for AI Processing Pipeline for Meeting Transcripts Phase 1 directly with Harshini Vijay.

### 2026-05-27 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19e685581e77fbb1 — "Meeting assets for Meetings Backlog / Usage Data are ready!"
- **Summary:** Lalit + Varnika synced on usage data access (Metabase/Mixpanel credential issues), meeting transcript roadmap status (most items in planning/dev, resource constraints with Anuj split across goals + meetings), and UI redesign plans — Varnika flagged information density risk for new users.

### 2026-05-27 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19e68db3df86e116 — "Meeting assets for Meeting Transcript - Refinement are ready!"
- **Summary:** Architecture refinement call: team aligned on recommendation system design (Zoom transcripts → goals/action items/agenda/recognition queue); key decisions: priority levels over complex re-ranking, 1 fiscal year window for goals, 3-month window for recognition, Sagar's team owns architecture freeze and LLM engine integration.

### 2026-05-27 — slack
- **Who:** Sagar Bhat
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1779885872544779)
- **Summary:** Flagged he'll miss the meeting transcript sync due to a home situation; asked Lalit to confirm if anything changed from the plan discussed earlier that day.

### 2026-05-27 — slack
- **Who:** Tejas S
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B2C9ECV4Y/p1779888396295609)
- **Summary:** Flagged he'll miss the meetings transcript call; noted he's working on Synopsys regression dashboard; asked Lalit to surface anything requiring his attention.

### 2026-05-29 — slack
- **Who:** Harshini Vijay, Lalit Maharana
- **Where:** [DM](https://betterworks.slack.com/archives/D0B58DS1W1K/p1780036106277139)
- **Summary:** Harshini clarified two mutually exclusive transcript scenarios (Zoom-connected = auto-sync, no manual upload; Zoom-not-connected = manual upload only); Lalit confirmed Zoom takes precedence, attachments should split into "meeting transcript" vs "notes/files" types, and past meetings will allow manual transcript attachment since old Zoom meetings won't retroactively sync.

### 2026-06-01 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Sagar Bhat](https://betterworks.slack.com/archives/D0B1WU4C08Z/p1780297180379059)
- **Summary:** Lalit reached out to Sagar Bhat to set up a sync on meeting transcripts.

### 2026-06-01 — slack
- **Who:** Rinku Ravi
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B19L7D33M/p1780310988720169)
- **Summary:** Rinku asked whether user stories have been designed for Meeting Transcripts yet.

### 2026-06-01 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Rinku Ravi](https://betterworks.slack.com/archives/D0B19L7D33M/p1780313871677389)
- **Summary:** Lalit shared that ENG-82387 has been created so far, and flagged he still needs to discuss meeting-related stories with Anuj and Pankaj.

### 2026-06-02 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Sagar Bhat](https://betterworks.slack.com/archives/D0B1WU4C08Z/p1780378903603759)
- **Summary:** Lalit sent Sagar Bhat the ENG-79199 Jira link directly — likely active follow-up coordination after their June 1 sync to align on engineering scope.

### 2026-06-03 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1780489868706839)
- **Summary:** Sagar flagged he'd miss today's transcript connect; confirmed AI team walkthrough complete and POC for transcript processing is now underway.

### 2026-06-03 — slack
- **Who:** Lalit Maharana
- **Where:** [Group DM (Anuj Pancholi, Varnika Garg)](https://betterworks.slack.com/archives/C0B5XMSN155/p1780429179795989)
- **Summary:** Lalit shared detailed UI states spec for meetings/transcripts (object states per story, added to Confluence) and requested Varnika Garg review for coverage gaps.

### 2026-06-02 — gmail
- **Who:** Zoom (no-reply@zoom.us)
- **Where:** Email — "Meeting assets for Meetings Transcript - Daily Catchup are ready"
- **Summary:** Zoom meeting summary and action items from the June 2 Meetings Transcript Daily Catchup are available; recap mentions AI implementation discussions.

### 2026-06-03 — gmail
- **Who:** Sagar Bhat
- **Where:** Calendar — "Meetings Transcript - Daily Catchup" (Wed Jun 3 @ 7pm IST)
- **Summary:** Sagar Bhat declined the Meetings Transcript Daily Catchup meeting for June 3.

### 2026-06-03 — gmail
- **Who:** Nellie LeMonier
- **Where:** Calendar — "Meetings Transcripts - UX Sync" (Wed Jun 3 @ 11pm IST)
- **Summary:** Nellie LeMonier accepted the Meetings Transcripts UX Sync meeting scheduled for tonight.

### 2026-06-03 — gmail
- **Who:** Sarah Brose
- **Where:** Calendar — "Meetings Transcripts - UX Sync" (Wed Jun 3 @ 11pm IST)
- **Summary:** Sarah Brose accepted the Meetings Transcripts UX Sync meeting scheduled for tonight.

### 2026-06-03 — gmail
- **Who:** Cheryl Johnson (via Aha notification)
- **Where:** Email thread 19e8ebb06d193156 — "[AHA] Cheryl Johnson updated feature: AI Processing Pipeline for Meeting Transcripts"
- **Summary:** Cheryl Johnson (CPTO) updated the AI-201 feature record in Aha, signalling active executive-level engagement with the meeting transcripts pipeline.

### 2026-06-04 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1780555212521689)
- **Summary:** Asked Lalit to include Brahadeesh in all calls for this initiative; Brahadeesh will help Anuj with meetings-service engineering effort and contribute to plan/architecture discussions.

### 2026-06-04 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1780575460420809)
- **Summary:** Missed today's call; no new blockers; currently doing code review of calendar-integration PR to get conferencing data from calendar events.

### 2026-06-05 — slack
- **Who:** Hemant Kumar
- **Where:** #meeting-transcript-integration
- **Summary:** Missed today's catchup; working on quality testing the prompt for transcript processing and action item generation.

### 2026-06-05 — slack
- **Who:** Hemant Kumar
- **Where:** #pod-ai-platform
- **Summary:** Running small-scale Gemma tests (one meeting transcript), hitting max token limit; planning a load test to determine max concurrent request capacity.

### 2026-06-05 — slack
- **Who:** Lalit Maharana
- **Where:** DM — Pankaj Lohmor
- **Summary:** Asked Pankaj to create Jira stories per the meeting transcript plan.

### 2026-06-05 — slack
- **Who:** Lalit Maharana
- **Where:** DM — Rinku Ravi
- **Summary:** Shared a Google doc link (likely stories/planning doc for transcript feature) with Rinku.

### 2026-06-05 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19e92dbb11541e4b — "Meeting assets for Meetings Transcript - Daily Catchup are ready!"
- **Summary:** POC findings: context limit ~60k tokens (~1h meeting), 25s inference latency; Hemant applied schema-first prompting and 7 other techniques; next steps are LM-as-judge quality eval (Tejas to advise on GPT-5 with temp=0) and load testing.

### 2026-06-05 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19e939793d054869 — "Meeting assets for Nellie / Lalit - Roadmap priorities are ready!"
- **Summary:** Duplicate Aha ticket for "transmit from external meeting tools" flagged for closure; Lalit to link it to the correct AI processing pipeline ticket (ENG-79199).

### 2026-06-08 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1780900025482199)
- **Summary:** Lalit posted ENG-79199 link in the channel sharing that stories and related epics have been structured and detailed, inviting team to discuss and plan.

### 2026-06-08 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Harshini Vijay](https://betterworks.slack.com/archives/D0B58DS1W1K/p1780900615080239)
- **Summary:** Lalit DM'd Harshini Vijay with ENG-79199 link; newly added stories ready to discuss.

### 2026-06-08 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Varnika Garg](https://betterworks.slack.com/archives/D0B2L15AY2W/p1780900638302939)
- **Summary:** Lalit DM'd Varnika Garg with ENG-79199 link; requested her review and suggestions on newly added stories.

### 2026-06-09 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1780986658445869)
- **Summary:** Following yesterday's call, raised two Zoom OAuth approaches for user-level transcript consent: (1) Zoom app with user-level OAuth, (2) Zoom app with admin-managed org-level OAuth + BW-managed user consent. Flagged that auth-proxy expertise (Danish / Integrations) is needed to pick; followed up asking whether the meetings service can call Zoom APIs for transcript download via auth-proxy without needing the user's token directly. Tagging Danish Sharma and Lalit to connect.

### 2026-06-09 — slack
- **Who:** Sagar Bhat
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1780981949949849)
- **Summary:** Standup update: discussed meeting transcript POC results and strategy with Hemant; planning next steps with Tanveer today for AI team handoff.

### 2026-06-09 — gmail
- **Who:** Jira Automation (jira@betterworks.atlassian.net → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ea784d08ff7c94 — "[JIRA] (ENG-79199) AI Processing Pipeline for Meeting Transcripts"
- **Summary:** Jira automation set start date on ENG-79199 to 2026-06-08, signalling the epic is now formally open for work scheduling.

### 2026-06-10 — slack
- **Who:** Hemant Kumar
- **Where:** [Group DM — Sagar Bhat, Hemant Kumar, Lalit Maharana](https://betterworks.slack.com/archives/C0B7KG9AZQV/p1781067440411349)
- **Summary:** Shared LLM quality evaluation prompt (JUDGE_SYSTEM) for scoring meeting transcript AI outputs on completeness, accuracy, summary quality, and third-speaker attribution — signals active AI quality work for the pipeline.

### 2026-06-10 — gmail
- **Who:** Anuj Pancholi (via Jira)
- **Where:** Email thread 19eacc61652f7b5c — "[JIRA] (ENG-82992) Spike: AI surface contract, meeting lifecycle infrastructure & state model"
- **Summary:** Anuj posted 4 detailed spike comments on ENG-82992 covering I/O contracts for post-meeting processing, pre-meeting brief, meeting lifecycle infrastructure, and meeting page rendering architecture.

### 2026-06-10 — gmail
- **Who:** Zoom (no-reply@zoom.us)
- **Where:** Email thread 19eb118477d54ba1 — "Meeting assets for Meeting Transcripts - Refinement are ready!"
- **Summary:** Zoom recap of refinement call where team reviewed all 7 epic stories for the transcript integration project.

### 2026-06-10 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781095674335789)
- **Summary:** Clarified AI pipeline architecture: REST API endpoints (not EDA listeners) will trigger insight generation; flagged that current ingestion is .txt upload to S3 and asked whether multi-source extensibility requires a different approach.

### 2026-06-10 — slack
- **Who:** Danish Sharma
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781092573478839)
- **Summary:** Confirmed design direction looks good; will be sharing HLD for the webhook gateway soon.

### 2026-06-10 — slack
- **Who:** Rinku Ravi
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B19L7D33M/p1781075210145209)
- **Summary:** Asked whether a dedicated standup exists for meeting transcripts; flagged integration-side delivery as a concern to watch.

### 2026-06-11 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781165179184129)
- **Summary:** Shared meeting-states reference document with Anuj Pancholi to guide engineering implementation of meeting lifecycle state transitions ("Download and open in browser, this covers the different states of meetings").

### 2026-06-15 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781530094707919?thread_ts=1781523006.582699&cid=C0ACYVAG5A8)
- **Summary:** Lalit pinged Sagar Bhat, Danish Sharma, and Anuj Pancholi in standup thread asking for progress updates on contract documentation — signals contract spec is now the active blocker being tracked.

### 2026-06-15 — gmail
- **Who:** Hemant Kumar (via Jira ENG-82389)
- **Where:** Email thread 19ecb061612c2d13 — "[JIRA] Hemant Kumar mentioned you on ENG-82389"
- **Summary:** Hemant confirmed quality milestone on the transcript POC: LLM achieves accurate source captioning with timestamps; shared speaker-attributed action item JSON from a real meeting (Sagar Bhat confirmed as owner of dummy API contract + Bhavesh loop-in for response structure finalization).

### 2026-06-15 — gmail
- **Who:** Anuj Pancholi (via Jira ENG-82992)
- **Where:** Email thread 19eacc61652f7b5c — "[JIRA] (ENG-82992) Spike: AI surface contract, meeting lifecycle infrastructure & state model"
- **Summary:** Anuj updated the post-meeting I/O contract comment in the ENG-82992 spike — active engineering documentation of the AI surface API contract is ongoing ahead of dummy API handoff to meetings team.

### 2026-06-16 — slack
- **Who:** Prasanna Poojary
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1781589004503929)
- **Summary:** Prasanna called the team to review Meeting Transcripts Epic tickets ahead of a 3pm story-pointing session, asking members to come prepared with questions for Lalit.

### 2026-06-16 — slack
- **Who:** Tanveer Farooq
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781592143010799)
- **Summary:** Tanveer scheduled a 4:30pm team alignment call to review high-level items (attendees: Sagar, Anuj, Lalit, Pankaj, Danish, Sriram).

### 2026-06-16 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781607336644569)
- **Summary:** Anuj shared a Google Doc in the channel ahead of the 4:30pm alignment call (likely architecture or design spec).

### 2026-06-16 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781611668063139)
- **Summary:** Sagar shared three Claude.ai design prototypes — Zoom Integration Flow, Meetings AI page UI, and Create Goal Flow — posted after the 4:30pm alignment call.

### 2026-06-16 — gmail
- **Who:** Tanveer Farooq (invite to lalit.maharana@betterworks.com et al.)
- **Where:** Email thread 19ecf29953d6cb08 — "Invitation: Project Plan | Meeting Transcript @ Tue Jun 16, 2026 4:30pm – 5pm (IST)"
- **Summary:** Calendar invite for "Project Plan | Meeting Transcript" team sync Jun 16 4:30–5pm IST; attendees include Sriram, Anuj, Pankaj, Sagar, Danish, and Lalit.

### 2026-06-17 — slack
- **Who:** Danish Sharma
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781695833385089)
- **Summary:** Danish announced PTO June 18–24 (key delivery risk: Zoom OAuth implementation lead out for a week); offered to share the authn-proxy branch link covering Zoom OAuth setup with Anuj Pancholi by EOD today.

### 2026-06-18 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Harshini Vijay](https://betterworks.slack.com/archives/D0B58DS1W1K/p1781774945153469)
- **Summary:** Lalit sent detailed QA/UX feedback to Harshini Vijay on the Meetings flow — flagging missing transcript while AI prep icon is shown, checkbox design issues in agenda and action items, missing delete/refetch transcript options, inconsistent zoom icon states across meeting types, and action item completion discrepancy vs. goal creation flow.

### 2026-06-19 — slack
- **Who:** Nellie LeMonier
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1781822492948249)
- **Summary:** Nellie reassigned the Webhook spike (ENG-82678) to Okan, who has bandwidth to explore and build out the capability; Danish is on PTO Jun 18–24 (Zoom OAuth lead absent for a week), making this handoff timely.

### 2026-06-22 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782109493847029)
- **Summary:** Sagar flagged he'll miss today's standup — third consecutive standup absence flagged in this channel (Jun 3, Jun 9 pattern); Danish still on PTO, so two senior leads are simultaneously unavailable today.

### 2026-06-24 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ef592c2dbdfe94 — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Lalit/Nellie 1:1 (Jun 23): Lalit mentioned receiving a contract for meeting transcripts covering through July, and flagged feeling slow on progress with integrations and meetings teams; Nellie offered support.

### 2026-06-25 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Harshini Vijay](https://betterworks.slack.com/archives/D0B58DS1W1K/p1782364900125659)
- **Summary:** Lalit flagged a #meeting-transcript-integration thread to Harshini noting the team "seems confused" — possible alignment gap on AI Meeting Prep spec requiring Lalit/Harshini follow-up.

### 2026-06-25 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782372946300089)
- **Summary:** Sagar posted a detailed AI Meeting Prep + Meeting Recap schema proposal: Meeting Prep pulls last 4 meetings, is persona-specific (manager gets coaching_cards/attention_flags/goal_signals; peers/direct-reports get my_wins/my_commitments/recurring_topics), and is refreshable; Meeting Recap uses per-meeting transcript data in persona-agnostic structured format. TODO: Lalit and Harshini to decide which keys to surface in the UI.

### 2026-06-25 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Jason Sites](https://betterworks.slack.com/archives/D0BD2S67MUJ/p1782374724075319)
- **Summary:** Lalit reached out to Jason Sites asking (1) whether an endpoint exists to search users by skills and proficiency levels to surface mentors within an org, and (2) whether current skill/proficiency data per user can be fetched — to power skill recommendations derived from meeting transcripts, Slack conversations, and Jira updates.

### 2026-06-26 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Tanveer Farooq](https://betterworks.slack.com/archives/D0B90D9LQ74/p1782461986469199)
- **Summary:** Lalit asked Tanveer to add end dates to meeting transcript tasks and share status with Sriram — signals active timeline management on ENG-79199.

### 2026-06-29 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782721102536089)
- **Summary:** Sagar raised a UX question about three separate refresh buttons (for meeting prep, recap, and recommendations), questioning whether a single unified refresh would be less confusing; thread resolved with Lalit confirming a unified refresh that updates all stale AI-connected parts at once is the right direction.

### 2026-07-01 — gmail
- **Who:** Tanveer Farooq (tanveer.farooq@betterworks.com)
- **Where:** Email thread 19f171135767e994 — "Updated invitation: Daily Scrum | Meeting Transcript @ Weekly from 12pm to 12:30pm on weekdays"
- **Summary:** Daily standup for meeting transcript formalized as a weekly recurring scrum (Mon–Fri, 12–12:30pm IST) starting Jun 29; full cross-pod attendee list (Harshini, Anuj, Pankaj, Prasanna, Sagar, Danish, Varnika, Hemant) — signals structured delivery cadence is now in place.

### 2026-07-01 — gmail
- **Who:** Tanveer Farooq (tanveer.farooq@betterworks.com)
- **Where:** Email thread 19f17440d4c52779 — "Invitation: Estimations | Meeting Transcript @ Tue Jun 30, 2026 3:30pm – 4pm (IST)"
- **Summary:** Tanveer scheduled an estimations call for the meeting transcript epic with Lalit, Hemant, Anuj, Sagar, Danish, and Hiten — signals active sprint planning and story-pointing effort is underway.

### 2026-07-01 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782889916781049)
- **Summary:** Asked Anuj Pancholi to share transcript pre-processing validation details that the meetings team will apply before passing data to AI for recommendation generation.

### 2026-07-01 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782890101487809)
- **Summary:** Outlined transcript validation plan: MIME type (vtt/txt), max 5 MB file size, valid VTT with speaker tags, unique speaker tags attributed to BW users in metadata; not yet implemented.

### 2026-07-01 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782891054483569)
- **Summary:** Flagged edge states to document and handle in transcript processing: multiple transcripts, more than 2 participants, dropped-meeting (half transcript), and conference room device joining.

### 2026-07-01 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782891406248169)
- **Summary:** Clarified AI generation logic: upcoming meetings → generate Prep + Recap + Recommendations; past meetings with added/updated transcript → generate Recap only (refresh Prep and Recommendations if doable). Tagged Anuj Pancholi and Sagar Bhat.

### 2026-07-01 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Harshini Vijay](https://betterworks.slack.com/archives/D0B58DS1W1K/p1782890631904329)
- **Summary:** Asked Harshini to address remaining Figma design gaps: past meetings transcript flow (full CRUD), AI component feedback elements (like/dislike/copy), and combined Zoom and meeting updates view.

### 2026-07-01 — slack
- **Who:** Varnika Garg
- **Where:** [Group DM — Varnika Garg, Harshini Vijay, Lalit Maharana](https://betterworks.slack.com/archives/C0B8WG1RRP0/p1782895058105479)
- **Summary:** Active design review thread for overall meetings transcript designs — Varnika, Harshini, and Lalit collaborating on design coverage.

### 2026-07-01 — slack
- **Who:** Hemant Kumar
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782902008622149)
- **Summary:** Asked Tanveer to share the tracker sheet with the AI team to help keep transcript work on track — signals need for shared progress visibility across pods.

### 2026-07-02 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1782975148017229)
- **Summary:** Clarified refresh semantics in standup thread: Recap is persona-agnostic and refreshes for all users simultaneously; Prep and Recommendations are persona-specific and refresh only for the requesting user — key design decision now documented in channel.

### 2026-07-02 — slack
- **Who:** Lalit Maharana
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1782985152219739)
- **Summary:** Posted <!here> in #pod-ai-platform inviting Sagar and Hemant to today's scrum to discuss the AI meeting transcripts plan and architecture and share status updates asynchronously before the call.

### 2026-07-02 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f2230bda469668 — "Meeting assets for Sagar / Lalit are ready!"
- **Summary:** Sagar/Lalit sync: Sagar is designing DB schema for transcript management (series+instance IDs, transcript-source enum, hash to avoid reprocessing); Hemant integrating transcript processing pipeline; Sagar to create dummy APIs by evening to unblock meetings pod; target August production release; Lalit to clarify scope of learning recommendation engine work with Nitish.

### 2026-07-02 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f2178b570ee52b — "Meeting assets for Hemant / Lalit are ready!"
- **Summary:** Hemant/Lalit catch-up: Hemant confirmed transcript implementation has started; team split suggested as 80% AI team work / 20% misc; Lalit to focus on meeting transcripts in July; Hemant tracking 3 Jira tickets for prompt migration to DB (running in parallel with Gemma upgrade).

### 2026-07-02 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f21b9876d830cf — "Meeting assets for Tanveer / Lalit are ready!"
- **Summary:** Tanveer/Lalit intro sync: Tanveer manages 4 teams including meeting transcripts; confirmed dev-complete and tested by August 15 for summer release; Lalit to support hackathon in person; Tanveer to schedule requirements call next week.

### 2026-07-02 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f2169cb36d112f — "Meeting assets for Aakansha / Lalit are ready!"
- **Summary:** Aakansha/Lalit status sync: discussed AI processing pipeline for meeting transcripts and skill-to-learning matching; Aakansha flagged tokenizer implementation risk — suggested validating and potentially removing the tokenizer before full build to avoid blockers; Lalit working on Gemma upgrade and LLM prompt management in parallel.

### 2026-07-03 — slack
- **Who:** Laurie Hawco
- **Where:** [#ask_rypple](https://betterworks.slack.com/archives/)
- **Summary:** Gen 3 "Meetings" page shipped in Ask Rypple — AI-powered meeting prep and commitment tracking across Today/My Schedule/Completed sections; stats bar shows meetings, commitments (including overdue); AI insights surfaced per meeting with voice+text continuity and Slack integration. Signals internal bar for meeting intelligence UX that AI-201 will need to match or exceed.

### 2026-07-06 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1783342118000819)
- **Summary:** Lalit shared a Google Doc capturing consent, sensitivity, data-availability, and user-expectation scenarios for meeting transcripts (post-catchup); tagged Sagar, Hemant, Anuj, and Harshini Vijay for discussion in next catchup — input required before Sagar's prompt-engineering can proceed.

### 2026-07-06 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f3886584065824 — "Meeting assets for Integrations/AI Cross Team Sync are ready!"
- **Summary:** First weekly alignment call for summer projects between the integrations and AI teams; meeting summary and action items now available in Zoom.

### 2026-07-06 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f38610c62f7d73 — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Nellie and Lalit discussed several tactical items and goals for AI projects; meeting summary and action items now available.

### 2026-07-07 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f3b46a633d2b8e — "Meeting assets for Meetings AI Jira Realignment are ready!"
- **Summary:** Hemant and Lalit discussed implementation of consent-based data processing for meeting transcripts; Jira realignment session with action items now available.

### 2026-07-06 — Lalit/Nellie 1:1 (zoom)
**Source:** Zoom — "Lalit / Nellie 1:1" 2026-07-06 (UUID 22045743-D219-45C6-AA3D-E13DB53C05F1)
**Type:** commitment
**Owner-impact:** Lalit, Nellie, Brian Jacobs (InfoSec)

Lalit and Nellie kicked off the InfoSec review process for meeting-transcript consent: document consent/wording on Confluence, then send to Brian Jacobs (Head of InfoSec) for review ahead of the summer release, following the same process used for MCP; a walkthrough with the architect (and Nellie) will follow. Separately, webhook-ownership scope was clarified — AI-specific features (meeting transcripts, TechWolf, PDP) must be covered by the inbound webhook framework regardless of which team builds it, with Lalit driving clarity on what the integration team delivers.

**Implication for ranking:** InfoSec sign-off is now a named, scheduled gate ahead of summer release — track alongside the transcript delivery timeline; webhook ownership ambiguity (integration team vs. Okan's spike vs. AI team) remains unresolved and worth flagging in refinement.

### 2026-07-07 — Meetings AI Jira Realignment (zoom)
**Source:** Zoom — "Meetings AI Jira Realignment" 2026-07-07 (UUID 05F5F260-81F1-4BBC-8993-F70275DAF83E)
**Type:** scope-decision
**Owner-impact:** Hemant, Lalit, InfoSec

Hemant and Lalit locked the consent model for recap/prep generation: full consent required for any transcript-derived recap (any non-consenting participant excludes the transcript); notes/agenda/action items are generated implicitly and aren't consent-gated; an unplanned third-party join discards the entire recap; retroactive consent has no backfill; revoked consent halts future generation but retains past artifacts pending InfoSec confirmation. Recommendations will no longer use the transcript at all — structured meeting data only. A series/instance-level sensitivity flag is under consideration, and edge-case work is estimated at 7–9 days.

**Implication for ranking:** Consent architecture is now concrete enough to unblock Sagar's prompt-engineering and Hemant's parsing work; InfoSec confirmation on retention policy is the remaining hard dependency before edge-case implementation starts.

### 2026-07-07 — gmail
- **Who:** Danish (via Zoom AI summary)
- **Where:** Zoom meeting "Webhooks" (email to lalit.maharana@betterworks.com)
- **Summary:** Danish reviewed his implementation of a webhook gateway service as a platform component — this is the inbound webhook for the transcripts ingestion pipeline (provider events → Kafka).

### 2026-07-08 — gmail
- **Who:** Harshini Vijay, Anuj Pancholi (via Zoom AI summary)
- **Where:** Zoom meeting "Lalit Maharana's Zoom Meeting" (email to lalit.maharana@betterworks.com)
- **Summary:** Harshini, Lalit, and Anuj discussed implementation of Zoom transcript integration; full meeting assets and action items available in Zoom.

### 2026-07-08 — slack
- **Who:** Anuj Pancholi
- **Where:** [#pod-meetings](https://betterworks.slack.com/archives/C035AAZ5P6H/p1783486970169059)
- **Summary:** Standup update: merging PRs in code review for meetings transcripts, actively working on transcripts tasks, one deployment issue in calendar service to resolve.

### 2026-07-08 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1783492874540969)
- **Summary:** Transcript standup check — Sagar pinged the channel to confirm standup attendance; thread has 5 replies suggesting discussion proceeded.

### 2026-07-08 — slack
- **Who:** Harshini Vijay
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1783510224923099)
- **Summary:** Three open design questions raised for Lalit and Anuj on Zoom connected-state behavior: (1) should manual upload be allowed when Zoom is connected? (2) what happens when two transcripts exist (Zoom + manual)? (3) confirmation needed on delete-Zoom-transcript and re-sync flow.

### 2026-07-07 — Webhook gateway architecture reviewed; positioned as shared platform component (zoom)
**Source:** Zoom — "Webhooks" 2026-07-07 (UUID E8683DD9-A5A8-409E-B39A-0B8A2D56276F)
**Type:** architecture
**Owner-impact:** Danish, Okan, Nellie, JB (App Platform), Sagar, Hemant

Danish walked the team through the inbound webhook gateway service that AI-201's Zoom transcript ingestion depends on: an auth-proxy-managed layer that issues unique webhook URLs/credentials per vendor-org for individually-provisioned vendors (Docebo, LinkedIn Learning), but requires manual CLI provisioning for Zoom's shared-webhook/marketplace-app model. The gateway does enrichment, Redis-based deduplication, and CRC handshake for Zoom, publishing to internal Kafka topics without schema validation (deferred, to keep latency low). Okan pushed for aligning the event schema to Cloud Events standards and flagged that Zoom's shared-webhook pattern (vs. per-org webhooks used by other vendors) may need a JIRA ticket to formalize whether it's industry-standard or a one-off. Group agreed to position this as a reusable platform component, not a transcripts-only build.

**Implication for ranking:** Confirms the webhook gateway is now a cross-project dependency (transcripts + future integrations), raising the bar on review requirements — JB (App Platform) and InfoSec sign-off both needed before Danish's PR merges, which could add lead time to AI-201's transcript-ingestion critical path.

### 2026-07-08 — Three-level consent model locked; series-level checkbox deferred to follow-up; sensitive-flag + manual-upload flows designed (zoom)
**Source:** Zoom — "Lalit Maharana's Zoom Meeting" 2026-07-08 (UUID 30528AE0-B600-4415-8D59-F6C9827F296A)
**Type:** scope-decision
**Owner-impact:** Lalit, Harshini, Anuj, AI team (sensitive-flag regeneration)

Lalit, Harshini, and Anuj locked the consent model for Zoom transcript ingestion: org-level + user-level consent via the global "Connect Apps" side panel (covers all future series by default), plus a series-level "Sync meeting transcripts" checkbox (default ON, opt-out per series) — but the series-level checkbox is explicitly deferred until after core ingestion + AI insights ship, to avoid delaying delivery. Existing series get a Connect banner + confirmation pop-up rather than a full consent re-flow. A per-instance "sensitive" flag was designed: transcript is stored but never sent to AI, and if flagged post-ingestion, recap/prep get regenerated without that transcript (pending AI-team feasibility check). Manual upload when Zoom is connected only unlocks after the user deletes the Zoom transcript; multiple file uploads supported; upload/paste stays open both before and after meeting-end to avoid users forgetting.

**Implication for ranking:** Two open risks worth tracking for scope creep: (1) the Zoom-vs-manual-upload race condition (simultaneous arrival) has no finalized resolution strategy, and (2) sensitive-flag-triggered regeneration of recap/prep needs AI-team sign-off — both were pushed to a Lalit/Anuj follow-up later the same day rather than resolved in this session.

### 2026-07-08 — Webhook ownership resolved (India/AI team, not Integrations); JB+JZ review + InfoSec gate added; summer delivery reconfirmed (zoom)
**Source:** Zoom — "Nellie / Lalit" 2026-07-08 (UUID 01A86199-2B52-4C03-8F03-CBAB29BE3129)
**Type:** scope-decision + risk
**Owner-impact:** Lalit, Nellie, Danish, Okan, JB, JZ

Nellie resolved a cross-team friction point: the India/AI team (not Integrations) will own the inbound webhook implementation, closing out Okan's concern about being sidelined after his spike research. As a condition of moving forward, **JB and JZ (system architects) must both be added to the webhook PR review**, and an **InfoSec review is required before release** — formalizing the review gate already flagged in the 2026-07-07 Webhooks meeting. Lalit to nudge Danish to submit the PR and set up the review call, and to brief JB directly given the integrations team has been building without his visibility. Separately, Lalit reconfirmed to Nellie that the Zoom transcript feature is on track for summer delivery, with Sagar and Hemant doing one review round.

**Implication for ranking:** Adds two named-approver gates (JB, JZ) plus InfoSec sign-off ahead of merge — consistent with the 2026-07-07 entry's flagged risk, now confirmed as a hard requirement rather than a proposal. Worth tracking whether these reviews get scheduled promptly given Danish is the sole implementation owner.

### 2026-07-09 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1783587824644329)
- **Summary:** Resolved Harshini's 3 open design questions from Jul 8: (1) manual upload is the default state; (2) when Zoom is connected it takes precedence — multiple Zoom transcripts shown via a dropdown to switch between them; (3) delete = soft delete (hide from user, not hard delete). Also raised open question to Hemant and Sagar on how the inference layer should handle 2 simultaneous Zoom transcripts — Anuj can pass multiple S3 links via the event payload.

### 2026-07-09 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1783587574873209)
- **Summary:** Called for testing on real prod data before committing to a confidence-threshold cutoff for AI output display — decision on threshold deferred until real-data quality is observed.

### 2026-07-09 — Live drop/rejoin test surfaces unresolved multi-transcript handling for disconnected participants (zoom)
**Source:** Zoom — "Lalit Maharana's Zoom Meeting" 2026-07-09 (UUID 58375598-8D6D-4FB8-AEF3-1A38D65BE027)
**Type:** open-question
**Owner-impact:** Lalit, Sagar, Hemant

Lalit, Hemant, and Sagar live-tested the scenario where a participant drops and rejoins a Zoom meeting, to check whether the pipeline correctly merges or splits the resulting transcripts. No resolution was confirmed in this session — it's unclear whether to use the same transcript code or create separate records for drop/rejoin events. Transcript input via paste/upload and UI drop-down access were reconfirmed as already working; Sagar to verify whether a second transcript is captured correctly after the test drop/rejoin.

**Implication for ranking:** Transcript merge/split behavior on disconnect is a real edge case for AI-201 pipeline design — ties directly to the S3-link deduplication question raised in the same day's ticket-reorg session (see entry below) and should be resolved together, ideally before DB schema (ticket 282135) is finalized.

### 2026-07-09 — Confirmed: multi-segment recordings each produce separate transcripts; host reassignment not required with one participant remaining (zoom)
**Source:** Zoom — "Lalit Maharana's Zoom Meeting" 2026-07-09 (UUID EE7E238F-B148-4AA3-BBEA-65434FD93331)
**Type:** architecture
**Owner-impact:** Sagar, Lalit, Hemant

Follow-up live test to the drop/rejoin session above confirmed two concrete pipeline-relevant behaviors: (1) multiple short start/stop recordings within one meeting each generate a separate transcript, and (2) host reassignment is not required when the host drops as long as at least one other participant remains on the call. This is a firm design constraint — the AI-201 pipeline must expect and reconcile multiple transcript segments per meeting rather than assuming a strict one-to-one mapping.

**Implication for ranking:** Directly informs the multi-transcript reconciliation logic still open from the prior test — no scope change, but narrows the open question to "how to merge known multi-segment transcripts" rather than "whether they occur."

### 2026-07-09 — Jira ticket breakdown reorganized for the transcript-processing pipeline (zoom)
**Source:** Zoom — "Lalit Maharana's Zoom Meeting" 2026-07-09 (UUID FCE75A4F-7D35-4338-ABD1-0CEC2715CBAD)
**Type:** scope-decision
**Owner-impact:** Sagar, Lalit, Hemant, Anuj

Hemant, Lalit, and Sagar reorganized the Jira ticket structure for the meeting-transcript pipeline: "Read from S3 and Process Transcript" combined into one ticket; ticket 82390 renamed to "Meeting Recap Generation"; Agenda Topic Extraction, Goal/Recommendation Extraction, and Summary/Action Item Extraction confirmed as distinct tickets; the callback-endpoint ticket renamed to "Update Endpoint"; infrastructure/pipeline work folded into the DB Schema Design ticket (282135) rather than split out; PII handling stays a standalone ticket for now. Open question on structuring the S3 link/meeting-ID folder for multiple submissions per meeting — to be deep-dived with Anuj.

**Implication for ranking:** Ticket structure now reflects actual pipeline stages; the S3-link-dedup logic here is the same open question as the drop/rejoin transcript-merge issue above and should be resolved as one piece of work, not two.

### 2026-07-10 — slack
- **Who:** Nellie LeMonier
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1783650240940589)
- **Summary:** Nellie raised consent clarification question: whether BW-level user consent (separate from Zoom OAuth) is required for transcript processing in the UI, and whether it extends to manually uploaded transcripts — open consent architecture question requiring Lalit/Anuj response.

### 2026-07-10 — slack
- **Who:** Anuj Pancholi
- **Where:** [#pod-meetings](https://betterworks.slack.com/archives/C035AAZ5P6H/p1783658488772859)
- **Summary:** Standup update: working on transcript validation and speaker attribution; finalized Zoom user consent schema with Hiten Khuman; Haven PRs merged after Ryan Mulready approval; code review of Hiten's authn proxy integration for Zoom pending.

### 2026-07-13 — slack
- **Who:** Lalit Maharana
- **Where:** [DM (self)](https://betterworks.slack.com/archives/D0B0W25MMV2/p1783912048564419)
- **Summary:** Week-of-Jul-13 focus plan allocates T1 (meeting transcripts) blocks: finalize recap/prep key data fields for Sagar (Mon Jul 13), write visibility-sharing decisions doc (Wed Jul 15), and resolve webhook routing (single vs per-org) with Pankaj+Danish + decide transcript TTL policy with Anuj (Thu Jul 16).

### 2026-07-13 — gmail
- **Who:** Tanveer Farooq
- **Where:** Email — "Canceled event with note: Daily Scrum | Meeting Transcript @ Tue Jul 14, 2026" (thread 19f599c372e7eb24)
- **Summary:** Daily Scrum | Meeting Transcript standup canceled for Jul 14 — reason: "Cancelling due to meetup" (India team hackathon offsite week begins Jul 13).

### 2026-07-10 — slack
- **Who:** Tanveer Farooq
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1783667099410749)
- **Summary:** Full project status for Jul 10: Integrations finalizing repo PR deployment (needs App Platform review); Meetings team working on manual upload/copy-paste, transcript validation, speaker attribution, authn proxy event consumption, and user consent; AI team refining transcript processing requirements; UI/UX deferred until post-hackathon (Mahesh's workflow); non-happy-flow inference testing underway with prod data via Maher guidance.

### 2026-07-20 — slack
- **Who:** Nellie LeMonier
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8)
- **Summary:** Nellie asked Tanveer to share the latest prototype/design flow being implemented for the Summer release Meetings/transcript feature.

### 2026-07-20 — slack
- **Who:** Harshini Vijay
- **Where:** DM — Harshini Vijay, Lalit Maharana
- **Summary:** Harshini asked Lalit to consolidate Figma comments on multiple Zoom transcript scenarios for MVP, linking to the relevant Figma design node.

### 2026-07-20 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8)
- **Summary:** Lalit shared the Meetings AI/Zoom Figma design link (node-id=384-27303) in the channel.

### 2026-07-20 — slack
- **Who:** Lalit Maharana
- **Where:** Group DM — Anuj Pancholi, Harshini Vijay, Lalit Maharana
- **Summary:** Lalit asked Anuj whether the meeting UUID is the same across events when replicating the multiple-transcript-files scenario that was unresolved the previous week.

### 2026-07-20 — UI nearly complete, working version targeted end of July; consent documentation and Brian review still open (zoom)
**Source:** Zoom — "Lalit / Nellie 1:1" 2026-07-20 (UUID B6EF1C50-F3E9-4118-92BC-BCCC98B81B35)
**Type:** status + open-question
**Owner-impact:** Lalit, Nellie, Brian

Lalit reported the Zoom transcripts UI is nearly complete with a working version expected by end of July; the timeline slipped somewhat due to Sagar's laptop issues plus additional edge cases surfacing. Two items remain open: preparing a document for Brian covering the consent-implementation details and getting his review, and working with Nellie to clarify and document how consent works end-to-end (including the admin perspective when connecting to Zoom). Nellie also shared a PM template and scheduled a walkthrough with JB to fill out the relevant summer-release sections.

**Implication for ranking:** Consent documentation (admin + end-user) is the remaining open item before the doc can go to Brian for review — worth timeboxing given the end-of-July target.

### 2026-07-21 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1784610216064229)
- **Summary:** Sagar nudged Lalit for finalized decisions on the non-happy path flow (when at least one user hasn't consented to Zoom transcript processing) — these have been pending a while and are compressing the AI implementation timeline. Also asked for an update on production data.

### 2026-07-21 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1784613235150309)
- **Summary:** Lalit confirmed consent model in response to Nellie: Zoom doesn't require auth for sharing transcripts, but given sensitivity of performance conversations, default is opt-in with user opt-out option; applies to both Zoom and manually uploaded transcripts.

### 2026-07-21 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1784614475041529)
- **Summary:** Lalit shared a synthetic meeting data generator tool on GitHub (bw-lalitmaharana/meeting-transcript-generator) and asked Hemant and Sagar to run it to generate test data while awaiting production data.

### 2026-07-21 — slack
- **Who:** Lalit Maharana
- **Where:** DM with Tejas S (https://betterworks.slack.com/archives/D0B2C9ECV4Y/p1784614886863409)
- **Summary:** Lalit asked Tejas to plan testing around meeting transcripts for coming weeks.

### 2026-07-21 — slack
- **Who:** Lalit Maharana
- **Where:** Group DM (Lalit, Anuj Pancholi, Harshini Vijay) (https://betterworks.slack.com/archives/C0BH0B92ECQ/p1784615097822289)
- **Summary:** Lalit shared the meeting-transcript-ai-scenarios.md Google doc and asked Harshini if she is covering those scenarios in her testing.

### 2026-07-22 — slack
- **Who:** Hemant Kumar
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1784701363950959?thread_ts=1783505512.819199&cid=C0ACYVAG5A8)
- **Summary:** No-transcript (non-happy) path eval results posted: 76 real + 6 low-signal synthetic meetings tested; blockers empty 62/76, decided empty 63/76, 28% had all 3 insight sections empty; groundedness 9.68/10 for real data but silent degradation risk (empty sections read as failure, not data gap); 4 hallucinations in one agenda-only meeting. Fixed output structure diverges from happy path — suggests separate schema for no-transcript flow. Cc: Jason Zhang, Sagar Bhat.

### 2026-07-23 — gmail
- **Who:** Tanveer Farooq (tanveer.farooq@betterworks.com)
- **Where:** Email thread 19f8da22712e7133 — "Invitation: Demo | Meeting Transcript @ Weekly from 12:30pm to 1pm on Tuesday (IST)"
- **Summary:** Tanveer Farooq created a recurring weekly Tuesday demo slot for the Meeting Transcript feature (12:30–1pm IST), with attendees including Lalit, Hemant, Harshini, Pankaj, Anuj, Prasanna, Sagar, Danish, and Hiten — signals a formal demo cadence is now established alongside the daily scrum.

### 2026-07-27 — gmail
- **Who:** Hiten Khuman, Lalit Maharana (via Zoom AI summary)
- **Where:** Email thread 19fa28f2fdbcb7f1 — "Meeting assets for Zoom Meeting are ready!"
- **Summary:** Hiten and Lalit held a last-mile UI implementation session covering Zoom consent modal/side panel, AI Prep/Recap/Suggestions component layout, admin settings for Zoom integration feature flag, refresh logic for Meeting Prep/Recap/Suggestions (independent refresh per component), partial-failure handling in AI processing pipeline, and schema changes needed to track AI recommendation acknowledgment — 7 action items logged to Hiten, 3 to Lalit.

### 2026-07-27 — slack
- **Who:** Tejas S
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B2C9ECV4Y/p1785144554741779)
- **Summary:** Tejas asked Lalit whether the Figma designs exist for sys-admin and AI-admin module flags for AI signal extraction from meeting transcripts — open design gap surfaced by QA.

### 2026-07-27 — slack
- **Who:** Varnika Garg
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B2L15AY2W/p1785159040601429)
- **Summary:** Varnika asked Lalit for the expected production date for the Meetings transcripts feature — stakeholder timeline check from the Meetings pod PM.

### 2026-07-27 — Meeting Prep/Recap/Suggestions refresh split into two levels; partial-failure handling locked as a hard requirement (zoom)
**Source:** Zoom — "Zoom Meeting" 2026-07-27 (UUID 8CD33C63-052C-49AA-A1F4-3D1602F1C7F0)
**Type:** architecture
**Owner-impact:** Hiten, Lalit

Hiten and Lalit worked through last-mile UI/architecture decisions for the AI Prep, Recap, and Suggestions components: refresh will support two independent levels — Meeting Level and Prep Summary — rather than one blanket refresh, and admin settings will expose a feature flag for enabling/disconnecting the Zoom integration at the org level. They locked partial-failure handling as a hard requirement (the AI processing pipeline must degrade gracefully per-component rather than fail wholesale on a single service outage) and agreed a schema change is needed to track and let users acknowledge AI-generated recommendations. Hiten owns 7 implementation tickets (consent modal, component UI, admin settings, refresh logic, schema); Lalit owns keeping tickets current and refining the AI feature-flag settings (1:1 summaries, generative AI).

**Implication for ranking:** Confirms per-component refresh + partial-failure handling as in-scope engineering work for ENG-79199; adds a schema item (recommendation-acknowledgment tracking) not previously logged here.

### 2026-07-28 — slack
- **Who:** Hiten Khuman
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1785241966137359)
- **Summary:** Raised product question on AI prep suggestion scope: should only show for the immediate next upcoming meeting in a recurring series, not all future instances — each upcoming instance should get suggestions only once its preceding meeting has completed.

### 2026-07-28 — slack
- **Who:** Lalit Maharana
- **Where:** [Group DM — Sagar Bhat, Hemant Kumar](https://betterworks.slack.com/archives/C0B7KG9AZQV/p1785236862773069)
- **Summary:** Asked Sagar and Hemant to proactively align with Tejas before a hard QA pass on meeting transcript scenarios scheduled imminently.

### 2026-07-28 — slack
- **Who:** Lalit Maharana
- **Where:** [DM — Varnika Garg](https://betterworks.slack.com/archives/D0B2L15AY2W/p1785220417988989)
- **Summary:** Asked Varnika whether the goals side-modal spike is complete, with a view to loading the goal form in a modal directly within meeting transcript rather than redirecting.

### 2026-07-28 — slack
- **Who:** Harshini Vijay
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B58DS1W1K/p1785216074103159)
- **Summary:** Flagged terminology conflict: Lalit's Figma comments suggest removing "AI" to just say "Transcripts", but Nataliya had previously specified "AI Transcripts" — asked whether to confirm with Paul or Nataliya before finalizing.

### 2026-07-28 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1785209402239229)
- **Summary:** Noted two P2 follow-through items: (1) notification to user when AI processing is ready, (2) department/group-level enablement control in admin settings for AI features.

### 2026-07-27 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19fa4a2fadc289e1 — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Zoom AI summary of Lalit/Nellie 1:1 now available; meeting covered AI development progress and project planning across active tracks.

### 2026-07-27 — gmail
- **Who:** Tejas S (tejas.s@betterworks.com → lalit.maharana@betterworks.com et al.)
- **Where:** Email thread 19fa3c9d10df6a8e — "Invitation: AI Meetings transcript discussion @ Tue Jul 28, 2026 11am – 11:30am (IST)"
- **Summary:** Tejas invited Lalit, Hemant, Sagar, and Riya to a 30-min "AI Meetings transcript discussion" at 11am IST Jul 28 — likely a pre-QA scenario alignment session.

### 2026-07-27 — gmail
- **Who:** Tejas S (tejas.s@betterworks.com → lalit.maharana@betterworks.com et al.)
- **Where:** Email thread 19fa3e93a31c44a7 — "Updated invitation: AI Meetings transcript discussion @ Tue Jul 28, 2026 3pm – 3:30pm (IST)"
- **Summary:** Tejas rescheduled the "AI Meetings transcript discussion" to 3pm IST Jul 28; same attendees (Lalit, Hemant, Sagar, Riya) — two discussion slots now calendared for the same day.

### 2026-07-30 — slack
- **Who:** Hiten Khuman
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1785394994511499?thread_ts=1785366298.655309&cid=C0ACYVAG5A8)
- **Summary:** Hiten shared Meetings-side Authn Proxy dependency tickets and asked Danish Sharma to share the corresponding proxy tickets: ENG-83977 (Calendar Integration — return conferencing data in events APIs/webhooks for Google/Outlook), ENG-84414 (Meetings Transcripts — persist OAuth data for Zoom in meetings-api from authn-proxy), ENG-82994 (Connect Zoom UX — banner, status indicator & OAuth handoff), ENG-84026 (Meetings — map calendar conferencing data to meeting series).

### 2026-08-04 — slack
- **Who:** Holly Wenneson
- **Where:** [#product](https://betterworks.slack.com/archives/C033TEH2T/p1785782062541549)
- **Summary:** Holly asked whether the transcript feature works only for 1:1s or for all meeting types; BetterBrain bot confirmed AI-201 (MEET-48) is scoped to 1:1s, with team meetings (MEET-52) tracked as a separate later item — signals external-facing scope ambiguity still circulating.

### 2026-08-04 — slack
- **Who:** Hiten Khuman / Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1785828880801309?thread_ts=1785414751.835999&cid=C0ACYVAG5A8)
- **Summary:** Hiten confirmed admin setting scope (prep, recap, recommendations, transcript tab, Zoom consent drawer); Lalit clarified the setting covers AI inference only (prep/recap/recommendations/close suggestions) — transcript tab, Zoom connect, and calendar side panel show by default independent of the setting.

### 2026-08-04 — slack
- **Who:** Lalit Maharana
- **Where:** [Group DM — Harshini Vijay, Lalit Maharana, Hiten Khuman](https://betterworks.slack.com/archives/C0BM2R0SM2B/p1785836135090559)
- **Summary:** Lalit decided on accordion UI for AI settings (header: "1:1s: AI based Insights"; sysadmin flag name: meetings_insights); confirmed 1:1 AI Meeting Summary and AI-based Insights are mutually exclusive — both cannot be enabled simultaneously.

### 2026-08-04 — slack
- **Who:** Bhavesh Vaviya
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785822642766479)
- **Summary:** PR review request (llm-engine PR #596) for NYU CS customer ticket fixing Meeting Summary issues; RCA documented in prior channel thread.

### 2026-08-05 — slack
- **Who:** Nellie LeMonier
- **Where:** [DM: Nellie LeMonier / Lalit Maharana](https://betterworks.slack.com/archives/D0B1DFSV5SR/p1785898492553639)
- **Summary:** Nellie asked Lalit for a walkthrough of all transcript-related Summer release updates (implemented or prototyped) to plan an upcoming IPP session; requested meeting Thu evening or Fri morning (Lalit's time) this week.

### 2026-08-05 — slack
- **Who:** Sriram CS
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1785903733430799)
- **Summary:** Clarified to Nataliya Kolb that current implementation pushes transcript data to agenda items, action items, and goals only — feedback and recognition generation are not in scope; Zoom is the sole supported source for Summer release.

### 2026-08-05 — slack
- **Who:** Hemant Kumar
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785915449350189)
- **Summary:** Hemant took a sick half-day; noted he released llmproxy to prod, attended the meeting transcript team call, and reviewed/refined meeting transcript PRs before signing off.

### 2026-08-05 — slack
- **Who:** Bhavesh Vaviya
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785922204476889)
- **Summary:** Flagged llm-engine migration failures on Rainforest (main-branch deployment broken); suspected meeting transcript demo changes deployed to Rainforest as the cause — confirmed in-thread by Sagar.

### 2026-08-05 — slack
- **Who:** Sagar Bhat
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785922624652439)
- **Summary:** Confirmed Rainforest llm-engine deployment failure is likely caused by AI meeting transcript demo changes previously deployed there.

### 2026-08-06 — slack
- **Who:** Bhavesh Vaviya / Nellie LeMonier
- **Where:** [#pod-ai-platform thread](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785941304497349)
- **Summary:** QA-verified fix for ENG-85446 (NYU AI Meeting Summary timing out) is release-ready on Rainforest; Nellie gated ship on NYU/Devon blessing — Bhavesh agreed to hold until Friday or Monday.

### 2026-08-06 — slack
- **Who:** Bhavesh Vaviya
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1786013337253499)
- **Summary:** PR #603 (llm-engine) converts HTML rich content to plain Markdown for LLM input; Meeting Summary shared notes is the first use case; FS, PS, and Skills flagged as follow-on scope to optimize tokens and latency.

### 2026-08-06 — slack
- **Who:** Tanveer Farooq / Nataliya Kolb
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1786020387847249)
- **Summary:** Nataliya Kolb requested a review demo; Tanveer scheduled it for Friday Aug 8 at 9:00 AM Nataliya's time / 9:30 PM IST — first external-stakeholder demo of the transcripts feature.

### 2026-08-06 — slack
- **Who:** Danish Sharma
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1786014359141329)
- **Summary:** Danish Sharma on PTO Aug 7 (traveling); one transcripts engineer unavailable — noted for sprint coverage awareness.

### 2026-08-07 — gmail
- **Who:** Lalit Maharana + Nellie LeMonier (Zoom AI summary via no-reply@zoom.us)
- **Where:** Email thread 19fd77e5419fea3b — "Meeting assets for Transcript Capabilities Walkthrough are ready!" (meeting 2026-08-06)
- **Summary:** Lalit walked Nellie through Rainforest features in Rainforest: Zoom integration accordion, three-level consent system (meeting/series/instance), AI settings toggle (AI insights vs existing AI summary — mutually exclusive), prep/recap/recommendations content; Nellie flagged UX concern with disconnected toggles and requested a Confluence enablement doc; next steps include splitting the Zoom integration PR, revisiting toggle UX, adding a series-level transcript opt-out toggle, and a Monday follow-up meeting.

### 2026-08-07 — gmail
- **Who:** Hiten Khuman (Jira notification via jira@betterworks.atlassian.net)
- **Where:** Email thread 19fd125fffed989f — [ENG-85171 Admin Setting for New Meetings AI Insights](https://betterworks.atlassian.net/browse/ENG-85171)
- **Summary:** ENG-85171 ("Admin Setting for New Meetings AI Insights") moved from In Progress → Code Review today; feature flag ENG-85171_meetings_ai_insights_orgsetting set.

### 2026-08-07 — gmail
- **Who:** Hiten Khuman (Jira mention via jira@betterworks.atlassian.net)
- **Where:** Email thread 19fdbc7a734c80bb — [ENG-82397 AI suggestions and completions - UI](https://betterworks.atlassian.net/browse/ENG-82397)
- **Summary:** Hiten @-mentioned Lalit on ENG-82397: "We won't be able to cover the completion in this ticket. We'll need to create a separate ticket for that." — AI completions UI is being descoped from the current ticket; a new ticket is needed.

### 2026-08-07 — gmail
- **Who:** Nellie LeMonier (Jira comment, surfaced in weekly digest via jira@betterworks.atlassian.net)
- **Where:** Email thread 19fd9aa8c9759872 — [ENG-85196](https://betterworks.atlassian.net/browse/ENG-85196) (Jira weekly update)
- **Summary:** Nellie commented on ENG-85196: "We should add multiple iterations around testing. What happens when a user enters the meeting..." — flagging a testing edge-case gap for the meeting-entry flow.

### 2026-08-07 — gmail
- **Who:** Sagar Bhat (Jira updates via jira@betterworks.atlassian.net)
- **Where:** Jira tickets ENG-83005 (Prep brief generation), ENG-83004 (Goal Signal Extraction), ENG-84147 (Infrastructure: Refresh), ENG-84148 (API contract & I/O endpoints)
- **Summary:** Sagar Bhat reassigned himself on four transcripts subtasks (replacing Hemant Kumar) and moved ENG-84147 + ENG-84148 from Ready for Refinement → In Progress — indicates a sprint assignment reshuffle with Sagar taking direct ownership of core pipeline tasks.

### 2026-08-10 — slack
- **Who:** Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1786343165059809)
- **Summary:** Confirmed MVP scope — process one Zoom transcript per 1:1 meeting for now; multi-transcript handling deferred as agreed in team discussion.

### 2026-08-10 — slack
- **Who:** Harshini Vijay
- **Where:** Group DM (Lalit Maharana, Hiten Khuman, Harshini Vijay)
- **Summary:** Proposed final copy text for transcript UI states — Zoom-connected: "Your transcript will be available after the meeting ends. You can also upload or paste a transcript."; no-Zoom: "You can upload or paste a transcript after the meeting ends."

### 2026-08-10 — slack
- **Who:** Hiten Khuman
- **Where:** Group DM (Lalit Maharana, Hiten Khuman, Harshini Vijay)
- **Summary:** Raising PR with updated transcript copy text ("You can manage the transcripts once the meeting is over"); Zoom-connected vs. non-Zoom copy split deferred to a separate PR — PR in progress as of EOD.

### 2026-08-11 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ff09d914b471fe — "Meeting assets for Meeting Transcripts - Jira Alignment are ready!"
- **Summary:** Zoom delivered meeting assets for a "Meeting Transcripts - Jira Alignment" session; recap notes the meeting focused on reviewing architecture, schema, and endpoints for AI-driven transcript processing.

### 2026-08-11 — gmail
- **Who:** Hemant Kumar (via Jira, jira@betterworks.atlassian.net)
- **Where:** Email thread 19fa4450180f5207 — "[JIRA] (ENG-82390) Meeting Recap Generation"
- **Summary:** Hemant Kumar moved ENG-82390 (Meeting Recap Generation) from "Ready for Refinement" → "Ready for Development" and added himself as co-assignee alongside Sagar Bhat — signals recap generation subtask has entered active development.

### 2026-08-12 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ff646824d49f32 — "Hiten Khuman has joined your meeting - Meetings transcripts Demo"
- **Summary:** Hiten Khuman joined a live "Meetings transcripts Demo" session with Lalit on Aug 12 at 7:30 PM IST — active end-to-end demo of the feature ahead of QA and IPP.

### 2026-08-12 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ff65d4c1e0ecff — "Meeting assets for Meetings transcripts Demo are ready!"
- **Summary:** Zoom delivered meeting assets from the Aug 12 Meetings transcripts Demo session with Hiten Khuman (16m 27s); recording and action items available — likely the IPP walkthrough prep or internal sign-off demo.

### 2026-08-13 — slack
- **Who:** Nellie LeMonier
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B1DFSV5SR/p1786590627844559)
- **Summary:** Nellie requested copy update in the AI insights admin settings: title → "1:1 Meetings: AI Insights"; subtext → "Generates meeting preparation, recommendations, and recaps based on meeting data and transcripts from the past 4 meetings." Also questioned whether to mention that it replaces the legacy AI Summary module, leaning toward silent deprecation over time.

### 2026-08-13 — slack
- **Who:** Nellie LeMonier
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B1DFSV5SR/p1786591603584119)
- **Summary:** Nellie asked Lalit to send IPP discussion questions for meeting transcripts by early next week so they can be distributed to participants ahead of the session — IPP prep timeline is now active.

### 2026-08-13 — slack
- **Who:** Lalit Maharana
- **Where:** [Group DM — Harshini Vijay, Lalit Maharana, Hiten Khuman](https://betterworks.slack.com/archives/C0BM2R0SM2B/p1786603140290949)
- **Summary:** Lalit relayed Nellie's settings copy feedback to the UI team: title "1:1 Meetings: AI Insights" and updated subtext mentioning transcripts from past 4 meetings; thread has 2 replies indicating active pickup by Harshini/Hiten.

### 2026-08-13 — slack
- **Who:** JIRA Nudge Bot
- **Where:** [#1-1s-devs](https://betterworks.slack.com/archives/C03QFQF5589/p1786597238146919)
- **Summary:** 8 Meetings items stuck today: In Progress — ENG-85841 (Zoom Transcript Ingestion, 1d, Anuj Pancholi), ENG-83977 (Calendar Integration conferencing data, 51d, Anirudh Atole); Ready for QA — ENG-82997 (AI Recap card UI, 12d, Hiten), ENG-82996 (AI Meeting Prep Card UI, 14d, Hiten), ENG-82397 (AI suggestions and completions UI, 9d, Hiten), ENG-84722 (Identity Autocomplete API, 19d, Ryan Mulready), ENG-84414 (Meetings Transcripts OAuth data persist, 41d, Hiten), ENG-84724 (Autocomplete Component, 19d, Ryan Mulready).

### 2026-08-13 — slack
- **Who:** Satish Tripathi
- **Where:** [#claude-qa-execution](https://betterworks.slack.com/archives/C0AQJ6KQRK2/p1786622559475659)
- **Summary:** QA Execution Complete for ENG-85691 (Meetings - Trigger AI Processing - Upload): CONDITIONAL PASS. Core upload + AI Recap pipeline works. Critical findings: (F2) file size enforcement ~1 MB vs. spec 20 MB / UI label 5 MB; (F5) AI suggested action items not rendering (blocks TC-008); Yellow findings: (F1) accepted formats mismatch (VTT/TXT only vs. spec VTT/SRT/DOCX/TXT); (F3) silent rejection of invalid types; (F4) paste field requires VTT only; (F6) no speaker mapping UI when speakers don't match participants.

### 2026-08-12 — Meeting Intelligence internal demo; enablement-doc + refresh-button-placement commitments (zoom)
**Source:** Zoom — "Meetings transcripts Demo" 2026-08-12 (UUID A4513217-6541-49B0-B050-E0641F4738FD)
**Type:** commitment
**Owner-impact:** Lalit, Nellie, Mary Makris, Hiten Khuman, Harshini Vijay, Tejas S

Hiten and Lalit walked Mary, Nellie, Harshini, Tejas, and Sagar through the AI meeting-intelligence feature end to end — admin/Zoom-integration setup, transcript upload (manual or automatic), and the recap/prep/goal-recommendation surfaces, including empty-state handling when a meeting has insufficient data. Mary confirmed AI prep draws on the last four calls. Lalit committed to updating the Confluence enablement doc with Phase-1 detail and notifying Mary once done, sharing the demo recording, and sharing the Sigma prototype link with attendees. Tejas raised whether the insights-refresh button (currently only at meeting level) should also appear at the prep level — open item, not yet decided.

**Implication for ranking:** No scope change; enablement-doc catch-up is a near-term dependency for GA readiness, and the refresh-button-placement question should be resolved before the UI work it touches (ENG-82996 AI Meeting Prep Card UI) is called done.

### 2026-08-14 — slack
- **Who:** JIRA Nudge Bot (automated sprint report)
- **Where:** [#1-1s-devs](https://betterworks.slack.com/archives/C03QFQF5589/p1786683640551469)
- **Summary:** Sprint stuck-items report: 12 Meetings items flagged — ENG-86043 (transcript content copy bug, PR open) and ENG-86085 (AI Completions for Covered Items, PR merged) in Code Review; 7 Ready for QA including AI Recap card UI (ENG-82997), Meeting Prep Card UI (ENG-82996), AI suggestions UI (ENG-82397), and Zoom OAuth persist (ENG-84414); ENG-83001 (copy/paste transcript) and ENG-83000 (manual transcript upload) In QA.

### 2026-08-18 — slack
- **Who:** Riya Malik
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1787055323331209)
- **Summary:** QA filed 3 new bugs against meeting transcript: ENG-86467 (AI Recap still shown after transcript deleted), ENG-86474 (AI Prep & Recommendations persist after all transcripts deleted), ENG-86512 (AI Prep & Recommendations not generated from last 4 meeting instances); tagged Lalit and Tejas.

### 2026-08-18 — slack
- **Who:** Nataliya Kolb, Nellie LeMonier, Hemant Kumar
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1786993641990539)
- **Summary:** Adoption-friction thread: Nataliya and Nellie aligned on removing user-level Zoom consent for initial rollout (re-introduce only on client request); Nellie also flagged VTT-only manual upload as a usability blocker and asked engineering to expand to SRT, DOCX, TXT and copy-paste (20 MB limit per original Confluence spec); Hemant cautioned that summary-only input is lossy vs raw transcript and recommended a feasibility study before broadening input types; Nellie scoped AI guardrails / transcript-redaction to winter release — immediate priority is hardening current feature before Aug 29 ship.

### 2026-08-18 — slack
- **Who:** Lalit Maharana, Hiten Khuman
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787039722420379)
- **Summary:** Consent-simplification design discussion: Lalit proposed mapping Zoom consent to org-level integration enablement (remove per-user Connect/Disconnect UI; always pass consent=true from backend) to reduce adoption friction; Hiten confirmed this is the lowest-effort path and noted the existing user-level consent tables become dead code — recommended removing them cleanly if user-level consent is not expected to return; Anuj and Tanveer cc'd.

### 2026-08-19 — slack
- **Who:** Sriram CS / Tanveer Farooq
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787134927452199)
- **Summary:** SCOPE RISK — Sriram flagged that Nellie and Anuj want user-level Zoom auth removed for the summer release; Tanveer responded that this is a full rework of already-implemented functionality, puts summer release at risk, and must not start until Lalit defines the approach to avoid rework; Lalit tagged to decide.

### 2026-08-19 — slack
- **Who:** Tanveer Farooq / Anuj Pancholi / Danish Sharma
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787139894471079)
- **Summary:** Infosec security review (Brian Jacobs) booked for Friday; team shared zoom transcript ingestion pipeline architecture doc (GitHub) and Integrations Webhook Gateway HLD (Google Docs) to support the review.

### 2026-08-19 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787137437496859)
- **Summary:** Requested Maher Hanafi approval to add more users to the Zoom Pro dev account — 5 existing licenses are insufficient for team testing; Tanveer and Lalit cc'd.

### 2026-08-20 — slack
- **Who:** Lalit Maharana
- **Where:** [DM → Nellie LeMonier](https://betterworks.slack.com/archives/D0B1DFSV5SR/p1787211817782069)
- **Summary:** Daily status update to Nellie: spikes underway for VTT format support in manual upload (Meetings + AI), auto-trigger logic (Meetings), and ENG-86526 AI insights trigger logic approach (Meetings + AI); Zoom auth simplification deferred to post-Sept 1 release; customer call next week may shape follow-up patch.

### 2026-08-20 — slack
- **Who:** Lalit Maharana
- **Where:** [Group DM → Mary Makris, Mollie Barz](https://betterworks.slack.com/archives/C0BR686MZ9R/p1787209690707589)
- **Summary:** Detailed admin controls & consent scope review: MVP includes org-level Zoom toggle, manual upload for all users, user OAuth consent flow, participant-consent gate, and org-level revocation; follow-up patch covers user-group/meeting-type config and per-meeting exclusion; GDPR deletion and audit log on-request only (no FE).

### 2026-08-20 — slack
- **Who:** Harshini Vijay
- **Where:** [Group DM → Lalit, Hiten](https://betterworks.slack.com/archives/C0BM2R0SM2B/p1787214770478699)
- **Summary:** UX copy decisions for Transcripts tab empty states: past-meetings empty state ("No transcript available / You can upload or paste one"); Zoom-connected active state vs. no-Zoom state copy variants under discussion with Hiten.

### 2026-08-20 — slack
- **Who:** Hiten Khuman
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787205707699269)
- **Summary:** ENG-86517 confirmed in progress (item #10 on the tracking sheet).

### 2026-08-21 — slack
- **Who:** Jason Zhang, Nellie LeMonier
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1787264951280959?thread_ts=1787235679.134349&cid=C04N1P7N1PT)
- **Summary:** Gemma 4 locale coverage confirmed for shared inference substrate: 31 of 33 locales covered OOTB (Malay and Khmer fall under 140+ pre-training scope and may need prompt tweaks); full locale testing planned (vs. only 8 languages validated for Llama); Nellie confirmed all 31 app-supported languages will work without English fallback — timing details to follow next week, not yet for customer communication.

### 2026-08-25 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787644442874939)
- **Summary:** Zoom transcripts not flowing into meetings — Lalit and Anuj tested and transcripts not reaching Kafka; Anuj Pancholi and Danish Sharma tagged to investigate.

### 2026-08-25 — slack
- **Who:** Nellie LeMonier
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1787637048471099)
- **Summary:** Nellie acknowledged the Kafka/transcript pipeline issue ("this must explain the issue I just posted about in the meeting transcripts channel"), signaling leadership awareness of the blockage.

### 2026-08-25 — slack
- **Who:** Anirudh Atole
- **Where:** [DM → Lalit Maharana](https://betterworks.slack.com/archives/D0BSA2Q57TM/p1787638685496559)
- **Summary:** ENG-86803 UI polish scope: transcript tab missing from 1:1 modal (Created 1:1 toast → View 1:1 flow), transcript tab icon update, remove stale "Selected transcript is used for AI Insights" copy after upload, upload/paste card spacing fixes.

### 2026-08-25 — slack
- **Who:** JIRA Nudge Bot
- **Where:** [#1-1s-devs](https://betterworks.slack.com/archives/C03QFQF5589/p1787634015732679)
- **Summary:** 7 stuck Meetings items flagged: ENG-85841 (Zoom Transcript Ingestion, 13d in Design Acceptance, Anuj), ENG-83000 (Manual Transcript Upload, 27d, Anuj), ENG-83001 (Copy/paste transcript, 20d, Anuj), ENG-85716 (Format Transcript Content on UI, 18d, Anirudh) — all aging, Anuj holds 3 of 4.

### 2026-08-25 — gmail
- **Who:** Ankit Sharma, Eden Owen (Jira → lalit.maharana@betterworks.com)
- **Where:** Email thread 1a038e20588a8253 — [JIRA] ENG-86512
- **Summary:** Bug: AI Prep and Recommendations not generated from transcripts in the last 4 meeting instances in all cases; Eden Owen assigned to sprint.

### 2026-08-25 — gmail
- **Who:** Hiten Khuman (Jira → lalit.maharana@betterworks.com)
- **Where:** Email thread 1a019efff547e28b — [JIRA] ENG-86526
- **Summary:** ENG-86526 (Logic for triggering AI insights in meetings based on transcripts) updated 2026-08-24: Hiten defined Event Automatic Action trigger rules; Harshini updated description with full event/condition matrix.

### 2026-08-26 — slack
- **Who:** Nellie LeMonier
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787684162562239)
- **Summary:** New consent design angle: capture/display AI meeting insights to the consenting individual only first; the other party gains access once they also consent.

### 2026-08-26 — slack
- **Who:** Anuj Pancholi
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787723377303389)
- **Summary:** Tested Zoom transcript flow on Rainforest — transcripts + recap + suggestion all visible; called with Lalit to discuss multiple transcript format support; will prepare format-shape list and implementation plan; follow-up with Satish Tripathi for edge-case testing.

### 2026-08-26 — slack
- **Who:** Sriram CS
- **Where:** [#pod-integrations](https://betterworks.slack.com/archives/C04011PT0NQ/p1787722247446989)
- **Summary:** Flagged that meeting transcript (INT-189 / ENG-84269 inbound webhook service) must go live this week; asked Danish Sharma if the inbound webhook is complete.

### 2026-08-26 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1787737439633969)
- **Summary:** Clarified recap/prep generation logic: each generation uses latest data at generation time; if meeting data/transcript changes, the nudge triggers the user to regenerate — recap is user-triggered, not automatic.

### 2026-08-26 — gmail
- **Who:** Nellie LeMonier (via Aha!)
- **Where:** Email thread 1a03c91573266de8 — "[AHA] Nellie LeMonier renamed…"
- **Summary:** Nellie renamed MEET-52 from "Meeting Intelligence Phase 2 - AI Processing" to "Conversational Intelligence Phase 2 - AI Processing" in Aha.

### 2026-08-26 — gmail
- **Who:** Lalit, Anirudh (Zoom AI summary)
- **Where:** Email thread 1a03d087e411a5d7 — "Meeting assets for Lalit / Anirudh are ready!"
- **Summary:** Meeting clarified product behavior and messaging for archived meetings in the transcript/AI surface.

### 2026-08-26 — gmail
- **Who:** Tejas, Lalit (Zoom AI summary)
- **Where:** Email thread 1a03cb8e2e6f4f88 — "Meeting assets for Tejas / Lalit - MT Test are ready!"
- **Summary:** Testing session covering Zoom/calendar/transcript integration flow on Rainforest.

### 2026-08-26 — gmail
- **Who:** Lalit, Nellie (Zoom AI summary)
- **Where:** Email thread 1a039671384e6bea — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Lalit and Nellie discussed implementation and challenges of meeting transcript synchronization.

### 2026-09-01 — slack
- **Who:** Tejas S
- **Where:** [DM with Lalit](https://betterworks.slack.com/archives/D0B2C9ECV4Y/p1788250386271409)
- **Summary:** Tejas asked Lalit whether multiple transcripts can flow into the same meeting — active implementation/UX question for the transcripts ingestion flow.

### 2026-09-01 — gmail
- **Who:** Nataliya Kolb
- **Where:** Calendar invite thread (1a059619e60f96b9) — "Meeting Transcripts Follow-up @ Tue Sep 1, 2026 8–8:30pm IST"
- **Summary:** Nataliya flagged a critical UX gap: manual transcript upload needs improvement to elevate Conversational Intelligence from good to great; invited Nellie, Sriram, Tejas, Varnika, Anirudh, Danish, Hiten, Satish, Tanveer for a focused follow-up session.

### 2026-09-01 — gmail
- **Who:** Nellie LeMonier (via Jira)
- **Where:** Jira ENG-86714 (thread 1a05932f37ee3564) — "AI Signal Extraction Phase 1.5 - Follow up items to phase 1 (Summer Patch)"
- **Summary:** Nellie added a comment on ENG-86714 asking to add a ticket to the epic (mentioning Lalit); Jira automation subsequently story-pointed the item at 3 points — new Summer Patch scope for AI signal extraction follow-on work.

### 2026-09-01 — gmail
- **Who:** Nellie LeMonier, Lalit Maharana (Zoom AI summary)
- **Where:** Email thread 1a05d6279eaa57ce — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Zoom transcript format testing confirmed both VTT variants uploadable (cloud recording with header + AI companion without); single-participant consent sysadmin setting to be refined and placed under Zoom integration; Zoom upload subtask ready for QA, then handoff to Champlain in 1–2 days.

### 2026-09-02 — gmail
- **Who:** Anirudh Atole (via Jira)
- **Where:** Email thread 1a033a69858c0df6 — [JIRA] (ENG-86804) AI Meetings : Inactive / Archived view
- **Summary:** ENG-86804 fix PR merged and deployed to Rainforest; AI insights description for Inactive/Archived view updated; QA re-verification by Satish Tripathi underway.

### 2026-09-03 — slack
- **Who:** Anuj Pancholi, Nellie LeMonier, Sriram CS
- **Where:** https://betterworks.slack.com/archives/C0ACYVAG5A8/p1788423202511609?thread_ts=1788388643.313799&cid=C0ACYVAG5A8
- **Summary:** Active design thread in #meeting-transcript-integration on calendar series linking/unlinking — Anuj clarified only the person who originally linked a series can unlink it; Nellie asked for step-by-step clarification; Sriram flagged that with 20+ 1:1s, bulk Google Calendar disconnect/reconnect is needed rather than per-event relink.

### 2026-09-03 — slack
- **Who:** Tejas S
- **Where:** https://betterworks.slack.com/archives/D0B2C9ECV4Y/p1788416936588689
- **Summary:** Tejas S asked Lalit whether ENG-87333 (Conversational Intelligence - multi-language support) benchmarking should run against the lite or larger Gemma model; planning two datasets — English-only baseline and multi-language — golden dataset setup for meeting insights is complete.

### 2026-09-03 — slack
- **Who:** Harshini Vijay
- **Where:** https://betterworks.slack.com/archives/D0B58DS1W1K/p1788415662488999
- **Summary:** Harshini raised UX question on whether to show "meeting just ended, transcript on the way" messaging for the most recent past meeting with no transcript yet.

### 2026-09-03 — slack
- **Who:** Lalit Maharana
- **Where:** https://betterworks.slack.com/archives/D0B90D9LQ74/p1788419904468759
- **Summary:** Lalit messaged Tanveer (and separately Danish) that the next phase of work is picking up MS Teams and Google Meet integration spikes to understand transcript ingestion flow; Danish currently on Techwolf skills integration spike first.

### 2026-09-03 — gmail
- **Who:** Harshini Vijay, Lalit Maharana (Zoom AI summary)
- **Where:** Email thread 1a065dde693b9b4d — "Meeting assets for Harshini / Lalit are ready!"
- **Summary:** Zoom integration test session in Champaign: found missing Zoom icon bug, discussed single-participant consent flow (one connected participant → insights for both), consent modal and header/banner design options; decision to finalize UI with Natalia before broader team review; team focused on series-level + instance-level consent cleanup before Teams/Slack/Jira integrations.

### 2026-09-04 — gmail
- **Who:** Satish Tripathi (via Jira)
- **Where:** Jira ENG-87271 — "Zoom cloud recording format support as txt files"
- **Summary:** ENG-87271 (story points 3, Anuj Pancholi) moved to In QA on 2026-09-03; automated QA verdict: FAIL — Satish Tripathi added screen-recording evidence; ticket needs re-work before release.

### 2026-09-04 — gmail
- **Who:** Tejas S (via Jira)
- **Where:** Jira ENG-87333 — "Conversational Intelligence - Language support beyond english"
- **Summary:** Tejas S shared detailed meeting-insights evaluation table in ENG-87333 Jira comment: golden dataset complete; benchmarked 211 close_action_item marks plus other action types across multi-language dataset — evaluation phase in progress.

### 2026-09-07 — slack
- **Who:** JIRA Nudge Bot (automated digest)
- **Where:** https://betterworks.slack.com/archives/C03QFQF5589/p1788753651118769
- **Summary:** #1-1s-devs Meetings sprint digest: 7 items need attention — In Progress: ENG-86315 (extended transcript upload support, Anuj, 3wd) and ENG-87274 (Org Setting gate before LLM calls, Hiten, 3wd); Code Review: ENG-86526 (AI insights nudge logic, Hiten, 7wd); Product Acceptance: ENG-84724 + ENG-84722 (Autocomplete, Ryan), ENG-87046 (Bug: transcript upload fails >973 KB, Anuj), ENG-85310 (UEFA sync stuck).

### 2026-09-07 — slack
- **Who:** Lalit Maharana, Harshini Vijay
- **Where:** https://betterworks.slack.com/archives/D0B58DS1W1K/p1788767251248369
- **Summary:** Lalit and Harshini discussed transcript-arrival → meeting-state transition design: when a transcript arrives or is uploaded for an upcoming meeting, the system should end that instance and move it to past, then create the next meeting instance; if transcript is later deleted and end time is still in the future, revert back to upcoming.

### 2026-09-07 — slack
- **Who:** Hiten Khuman
- **Where:** https://betterworks.slack.com/archives/D0BGD1M4RL5/p1788768930554909
- **Summary:** Hiten raised two engineering questions on the transcript-upload-triggered state transition: (1) what meeting time window to assign when the instance is immediately treated as past? (2) how can end time still be future if the meeting is considered past? — notes first point is doable but flags need to verify with Anuj to avoid conflict with auto-create instance logic.

### 2026-09-08 — gmail
- **Who:** Lalit Maharana, Nellie LeMonier (Zoom AI summary)
- **Where:** Email thread 1a08170d37a6eb24 — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Zoom assets for Lalit / Nellie 1:1 (2026-09-08); meeting focused on updates and issues related to the integration of AI and calendar features — likely includes MT status discussion.

### 2026-09-09 — slack
- **Who:** Rinku Ravi
- **Where:** https://betterworks.slack.com/archives/C01DLC66UU9/p1788938530807479
- **Summary:** Rinku gave recognition to Danish Sharma for completing the meeting transcripts and webhook feature end-to-end with ownership and precision.

### 2026-09-09 — slack
- **Who:** Lalit Maharana
- **Where:** https://betterworks.slack.com/archives/D0B2C9ECV4Y/p1788935519986239
- **Summary:** Lalit shared a Meeting Transcripts Observations spreadsheet (Google Sheets) with Tejas S.

### 2026-09-09 — gmail
- **Who:** Tejas S, Lalit Maharana (Zoom AI summary)
- **Where:** Email thread 1a084df10a7c12d3 — "Meeting assets for Tejas / Lalit - MT Test are ready!"
- **Summary:** Zoom MT Test session (2026-09-09); meeting quick recap focused on meeting transcripts, consent features, and related discussions.

### 2026-09-09 — gmail
- **Who:** (Zoom AI summary — participants unlisted in preview)
- **Where:** Email thread 1a08735a31ad4360 — "Meeting assets for Zoom Meeting are ready!"
- **Summary:** Zoom session recap (2026-09-09); meeting focused on understanding how the AI Companion and transcript features work — likely a discovery or orientation call on transcript functionality.

### 2026-09-10 — gmail
- **Who:** Harshini Vijay
- **Where:** Email thread 1a08982aa4017ec3 — calendar acceptance
- **Summary:** Harshini Vijay accepted "Meeting Transcripts - Phase 2 planning" for Fri Sep 11 12:30–1:00pm IST, confirming Phase 2 planning is on calendar with cross-functional attendance.

### 2026-09-11 — gmail
- **Who:** Lalit Maharana + Harshini Vijay
- **Where:** Zoom AI meeting summary email (thread 1a08f0495bb1387a) — Harshini / Lalit meeting 2026-09-11
- **Summary:** UX sync on Zoom AI transcript onboarding: agreed to add dismissible banners (host must enable Zoom AI, latest transcript link), improve past→upcoming meeting transition messaging, and add fallback manual Zoom Meeting ID entry; Lalit to create an onboarding-enhancements epic.

### 2026-09-15 — slack
- **Who:** JIRA Nudge Bot (release bot)
- **Where:** [#eng-releasemgmt](https://betterworks.slack.com/archives/C43EBBLCV/p1789468811166209)
- **Summary:** Haven v1.3446.0 deployed to production today — Meetings section includes ENG-86315 (extended transcript upload support, Anuj Pancholi), ENG-87480 (auto-sync calendar on Zoom connect, Anirudh Atole), ENG-87562 (consent modal UI + zoom connection status, Hiten Khuman), and ENG-87746 (bug: SRT transcript upload fails trigger-inference API, Anuj Pancholi).

### 2026-09-15 — slack
- **Who:** JIRA Nudge Bot (meetings board digest)
- **Where:** [#1-1s-devs](https://betterworks.slack.com/archives/C03QFQF5589/p1789444846736459)
- **Summary:** 10 Meetings items flagged today: 4 AI Notes/speaker-label bugs (ENG-87705, ENG-87704, ENG-87710, ENG-87707) merged in meetings-api PR#437 (Anuj Pancholi); 5 items in Product Acceptance including ENG-87274 (org-setting gate before LLM calls), ENG-86526 (nudge logic), ENG-87427 (calendar sync error); ENG-86315 pending Design Acceptance.

### 2026-09-15 — gmail
- **Who:** Lalit Maharana, Nellie LeMonier (Zoom AI summary)
- **Where:** Gmail thread 1a0a57b008d4da30 — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Zoom AI summary for Lalit/Nellie 1:1; recap covers UX improvements around meeting transcripts and Zoom integration.

### 2026-09-16 — gmail
- **Who:** Lalit Maharana, Tejas (Zoom AI summary)
- **Where:** Gmail thread 1a0a8d5445d475fb — "Meeting assets for Tejas / Lalit - MT Test are ready!"
- **Summary:** Post-release sync on Meeting Transcripts feature: Lalit and Tejas discussed tracking metrics for AI features following a recent broad release.

### 2026-09-16 — gmail
- **Who:** Zoom AI summary (meeting participants not identified in snippet)
- **Where:** Gmail thread 1a0a92915c011cf0 — "Meeting assets for Zoom Meeting are ready!"
- **Summary:** Zoom AI summary for unnamed meeting; recap focuses on UI improvements and messaging for meeting integration features.

### 2026-09-18 — gmail
- **Who:** Lalit Maharana, Harshini Vijay
- **Where:** Gmail thread 1a0b3665cf988184 — "Meeting assets for Harshini / Lalit are ready!" (Zoom AI summary)
- **Summary:** UX sync on transcript error handling — agreed to show which name didn't match in manual-upload error messages (skip complex mapping flow), keep post-meeting transcript availability messaging generic with manual upload/paste fallback, and explore a "transcript available" indicator; Lalit to scope valid UI scenarios and align with Arno Jones, Harshini to update Figma for Phase 2.

### 2026-09-18 — gmail
- **Who:** Nellie LeMonier
- **Where:** Jira ENG-86512 — AI Prep and Recommendations not generated from transcripts (last 4 meeting instances)
- **Summary:** Nellie made a sponsor-level update to ENG-86512 (01:15 AM PT); ticket has been actively worked since Aug 25 across Ankit Sharma, Eden Owen, Hemant Kumar, Sagar Bhat, and Riya Malik — Nellie's engagement today signals active priority attention on this production regression.

### 2026-09-21 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/) — 2026-09-21 13:09 IST
- **Summary:** Lalit shared a CS/Sales reference artifact on transcript upload support across all tools (Zoom, Teams, Google Meet, Granola, Fireflies, Webex, etc.), tagging Anuj Pancholi and Tanveer Farooq for review.

### 2026-09-21 — slack
- **Who:** Hiten Khuman
- **Where:** DM: Lalit Maharana, Hiten Khuman — 2026-09-21 12:28 IST
- **Summary:** Hiten flagged that ENG-87562 (consent modal text changes and Zoom connection status) has a backend dependency on his tickets and the feature flag will not be turned on yet; will coordinate with Anuj for deployment. ENG-86526 (nudge for AI insights in meetings) also referenced as a dependency.

### 2026-09-23 — gmail
- **Who:** Lalit Maharana, Tanveer Farooq (Zoom meeting)
- **Where:** [Zoom email — "Meeting assets for Tanveer / Lalit are ready!"](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1877099694673228734)
- **Summary:** Tanveer/Lalit Zoom session — roadmap for integrating Teams and Google Meet support as additional meeting transcript sources discussed.

### 2026-09-24 — slack
- **Who:** Brahadeesh Kishore
- **Where:** [#1-1s-devs](https://betterworks.slack.com/archives/C03QFQF5589/p1790247673451789)
- **Summary:** Brahadeesh flagged that the meeting series list API returns action item counts per participant separately, while the UI combines them; cross-checking against the detail page API which does show per-assignee action items — potential display inconsistency to watch.

### 2026-09-24 — gmail
- **Who:** Aakansha Srivastava (mentioned Lalit)
- **Where:** [Jira ENG-87328](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1877210784034181230)
- **Summary:** Spike ENG-87328 opened — Gemma to generate AI content in the user's locale instead of falling back to English; Aakansha Srivastava mentioned Lalit on the ticket, signaling PM input needed on locale requirements for meeting recap/prep output.

### 2026-09-25 — slack
- **Who:** Lalit Maharana
- **Where:** Group DM with Mollie Barz, Nellie LeMonier, Lalit Maharana — 2026-09-25 11:56 IST
- **Summary:** Lalit (OOO) confirmed to Mollie that old meeting AI summary is live in the conversations page between manager and employee, requires meeting AI summary enabled in both sysadmin and program management settings.

### 2026-09-25 — slack
- **Who:** Anuj Pancholi
- **Where:** [#pod-meetings](https://betterworks.slack.com/archives/) — 2026-09-25 10:12 IST
- **Summary:** Scrum update: spike output being added for auto-trigger inference spike; meetings series optimization PR and policy engine integration in meetings discussed; goals PR for insights env deployment (goals-api/pull/938) sent for review to Ajeet Maurya and Saurabh Pandey.

### 2026-09-25 — slack
- **Who:** Hiten Khuman
- **Where:** [#pod-meetings](https://betterworks.slack.com/archives/) — 2026-09-25 16:11 IST
- **Summary:** Critical performance optimization shipped for meetings series listing screen (ENG-88209_meeting_list_optimization); QA in progress on Rainforest; feature flag available to disable if blocking work is observed.

### 2026-09-28 — slack
- **Who:** Sagar Bhat
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1790600580990079)
- **Summary:** Merged AI Meeting Transcript multi-format processing changes; synced with AI Meeting Transcript team and Lalit on next-phase items and spike tasks; raised PRs to decouple llm-engine from embedding-api (talent-api/pull/712) and grant talent-api access to embedding schema (warehouse-db/pull/167).

### 2026-09-30 — slack
- **Who:** Lalit Maharana, Hiten Khuman, Harshini Vijay
- **Where:** Group DM (Harshini Vijay, Lalit Maharana, Hiten Khuman) — 2026-09-30 12:48–15:22 IST
- **Summary:** Active UX/implementation thread: Lalit asked for transcript-state icons in meeting accordions (pending/available/not-available variants for Zoom vs manual-upload), Hiten clarified on-demand transcript fetch is feasible for ended meetings but meeting-time-change scenarios need a separate spike; Harshini shared Figma designs for error component reuse; open question on whether transcript-arrival should auto-convert meeting to past-state or nudge user to reload.

### 2026-08-11 — meeting
- **Who:** Lalit Maharana, Sagar Bhat, Hemant Kumar
- **Where:** Zoom — "Meeting Transcripts - Jira Alignment" (16:02 IST, 1h05m); assets thread 19ff09d914b471fe
- **Summary:** Full architecture/schema/endpoint review. **DB schema** covers three areas — pipeline setup (task ID, instance ID, user), prep & recap data, recommendations; detail in new Confluence page 4350935050 (Sagar). **Endpoints** reviewed: trigger processing, get status, bulk accept, bulk decline, meeting recommendation, recap; **bulk ops handle 4 items per call**; trigger endpoint to add `stages` and `force_regeneration` params. **UI caps:** max 3 recommendations, 2 goal signals (Hemant) — Sagar argued 2 rather than 3 for attention flags and recap items, unresolved. **Reconciliation runs at meeting level and needs to move to user level** to stop duplicate recommendations for the same goal across meeting instances; Sagar to assess splitting goal extraction and reconciliation into separate tickets. **Turn IDs** — Sagar reopened the earlier decision to drop them. **Speaker attribution** confirmed single-pass only; multi-pass to be tested. Sagar proposed summary/blocker sizing key off *processed* transcript length rather than raw. Carry-forward criteria for recurring recap items raised but not defined. Actions: Hemant → share endpoint contracts; Sagar → attach schema/infra detail to ticket, implement bulk accept/decline business logic, implement reconciliation; Lalit → update documentation.

### 2026-08-11 — slack
- **Who:** Hiten Khuman, Lalit Maharana, Sagar Bhat
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1786435918603179?thread_ts=1786435918.603179&cid=C0ACYVAG5A8)
- **Summary:** **Manual transcript upload proceeds regardless of Zoom consent status.** Hiten asked whether AI insights should generate from a manually uploaded transcript when Zoom consent is absent; Lalit confirmed yes (14:17 IST). Sagar noted `transcript_enabled` is the consent flag and must be true for both users, and that differentiating manual vs automated would require a new param on the triggering API — otherwise both paths pass `transcript_enabled = true` plus the S3 URL. Sagar framed the implication directly ("does that mean a manual transcript upload override the user's personal consent?") and asked that the decision be **recorded somewhere for QA security testing** (14:58 IST). Sagar also asked (15:04 IST) whether the **source (manual/automated) should be persisted** for future use — **no reply in thread as of 8/12.**

### 2026-08-11 — slack
- **Who:** Tanveer Farooq, Danish Sharma, Asa Denton
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1786431628264999?thread_ts=1786431628.264999&cid=C0ACYVAG5A8)
- **Summary:** **Zoom App Marketplace publication raised as a release dependency.** Tanveer flagged that approaching release means the Zoom app likely needs listing on the Zoom App Marketplace, requiring third-party approval from Zoom with a long lead time — must start immediately. Danish shared Zoom's review-process/prerequisites doc and requested admin-level permission to create the production app in the Betterworks Zoom account and submit it for review. Asa Denton granted Danish the "Zoom for Developers" role (21:00 IST). Reactivates ENG-82987 (Zoom Marketplace/API feasibility spike, In Progress since 6/23) and makes Jira Q15 a live gate.

### 2026-08-11 — slack
- **Who:** Lalit Maharana
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1786433417524009?thread_ts=1784884825.161829&cid=C0ACYVAG5A8)
- **Summary:** P3 items logged below the P2 line — skill recommendations; Slack / Jira / Teams connections.

### 2026-08-11 — slack
- **Who:** Nataliya Kolb, Tanveer Farooq, Nellie LeMonier
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1786402255030289?thread_ts=1786402255.030289&cid=C0ACYVAG5A8)
- **Summary:** Nataliya requested a demo to see feature progress; scheduling friction across IST/PST (Friday off in India, US slots booked). Nellie offered 7am PST Thursday for 30 minutes with Natalia — stakeholder demand for a demo cadence continues alongside the existing Tuesday slot.

### 2026-10-20 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** [Jira mention — ENG-89631](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879523680891708781)
- **Summary:** Eden mentioned Lalit/Sarah Brose on ENG-89631 (additional logs + alerts for failures in event-based transcripts) asking for confirmation on the ticket — needs a PM reply.

### 2026-10-20 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** [Jira mention — ENG-89633](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879523669017010288)
- **Summary:** Same ask from Eden on ENG-89633 (reconcile meetings to available transcripts for edge cases) — Lalit or Sarah Brose to confirm.

### 2026-10-20 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** [ENG-86306 thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1875946699957757649)
- **Summary:** Native MS Teams transcript retrieval spike (Graph API) sprint field updated to Sprint 295 + 296 — carried over again.

### 2026-10-20 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** [ENG-88232 thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879110609880643696)
- **Summary:** Google Meet transcript support spike rolled from Sprint 296 into Sprint 297.

### 2026-10-20 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** [ENG-86326 thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879522551980134499)
- **Summary:** "Extract Developmental Signals from Meeting Transcripts" rolled from Sprint 296 into Sprint 297.

### 2026-10-21 — slack
- **Who:** Anuj Pancholi
- **Where:** #meeting-transcript-integration — 2026-10-21 12:04 IST
- **Summary:** Anuj shared a write-up, "meetings-transcripts-instance-matching-issues.md", on problems matching transcripts to meeting instances.

### 2026-10-21 — slack
- **Who:** Anirudh Atole, Lalit Maharana (to Asa Denton)
- **Where:** Group DM (Asa Denton, Lalit, Anirudh) — 2026-10-21 17:08–19:01 IST
- **Summary:** For the ENG-88232 Google Meet transcript spike, Anirudh and Lalit asked Asa for a non-production test Google Workspace domain (Business Standard or higher, transcripts on, 2–3 test users) with domain-wide delegation for the read-only `meetings.space.readonly` scope. Lalit framed it as winter-roadmap work that follows Zoom transcripts.

### 2026-10-21 — slack
- **Who:** JIRA Nudge Bot
- **Where:** #1-1s-devs — 2026-10-21 09:30 IST
- **Summary:** The Meetings bot lists 6 items needing attention: ENG-88232 (Google Meet transcript spike, Anirudh) has been In Progress for 3 working days, and 4 items are in Code Review, including bug ENG-89048 ("Calendar and zoom…").

### 2026-10-21 — gmail
- **Who:** Tanveer Farooq
- **Where:** [Updated invitation thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879652823617999565)
- **Summary:** The "Demo | Meeting Transcript" recurring meeting moved to every 2 weeks, Wednesdays 7:30–8 PM IST. Invitees include Nellie, Sagar, Hemant, Anuj, Anirudh and Jason Z, with Varnika and Sriram CS on cc.

### 2026-10-22 — slack
- **Who:** Nellie LeMonier
- **Where:** #meeting-transcript-integration — 2026-10-21 19:59 IST
- **Summary:** Feedback on Anuj's instance-matching doc: wants weekly volume per case and transcript coverage share before choosing a case to prioritise; recommends storing unmatched events in an "unmatched" table instead of dropping them.

### 2026-10-22 — slack
- **Who:** Lalit Maharana (to Holly Wenneson, Nellie)
- **Where:** Group DM Holly/Nellie/Lalit — 2026-10-21 22:15 IST
- **Summary:** Confirmed MS Teams transcript integration for conversational intelligence is planned for Winter.

### 2026-10-22 — slack
- **Who:** Anirudh Atole, Lalit Maharana (to Eden Owen)
- **Where:** Group DM Eden/Lalit/Anirudh — 2026-10-22 18:27–18:40 IST
- **Summary:** Asked who can approve a Google Workspace test setup (Business Standard, 1 domain, 3 users) for the Google Meet transcript spike ENG-88232 (Winter Google Meet integration); routed to Eden by Asa.

### 2026-10-22 — slack
- **Who:** Lalit Maharana, Harshini Vijay
- **Where:** #meeting-transcript-integration — 2026-10-22 12:31–14:07 IST
- **Summary:** Lalit clarified draft feedback applies only to pending recommendations (user is redirected to the draft form next time); Harshini deferred tech handling details to Eng.

### 2026-10-22 — slack
- **Who:** Hiten Khuman, Pankaj Lohmor
- **Where:** #pod-recognition / #pod-homepage — 2026-10-22 09:03–16:12 IST
- **Summary:** New shared Give Recognition component built for Meetings AI Suggestions (haven PR #7179), also replacing the homepage variant; Recognition pod approved.

### 2026-10-22 — slack
- **Who:** JIRA Nudge Bot
- **Where:** #1-1s-devs — 2026-10-22 09:30 IST
- **Summary:** ENG-88232 Google Meet transcript spike now 4 working days In Progress (Anirudh); ENG-89048 calendar/zoom bug in Code Review.

### 2026-10-23 — slack
- **Who:** Nellie LeMonier, Anuj Pancholi
- **Where:** #meeting-transcript-integration — 2026-10-22 21:29–21:32 IST
- **Summary:** Nellie asked whether the 3-hour instance-matching window explains skipped transcripts and proposed widening it to the full week (rescheduled meetings); Anuj confirmed backend uses UTC and ENG-89640 (recurrence-based matching window) recently passed QA.

### 2026-10-23 — slack
- **Who:** Anuj Pancholi
- **Where:** #meeting-transcript-integration — 2026-10-23 11:06 IST
- **Summary:** Transcript logging-changes PR in review (Hiten, Anirudh); pre-prod release planned today for the recurrence-based instance-matching window change.

### 2026-10-23 — slack
- **Who:** Sagar Bhat
- **Where:** #pod-ai-platform — 2026-10-22 20:53 IST
- **Summary:** Explored the feedback API for Meeting Transcripts; also hotfixed Gemma embeddings to prod and released latest llm-engine tag to internal + prod.

### 2026-10-23 — slack
- **Who:** Anirudh Atole
- **Where:** Group DM Maher/Lalit/Anirudh — 2026-10-23 13:41 IST
- **Summary:** Escalated Google Workspace test-tenant approval (Business Standard, 1 domain, 3 users) for Google Meet transcript spike ENG-88232 to Maher, per Eden.

### 2026-10-23 — slack
- **Who:** Tanveer Farooq
- **Where:** #meeting-transcript-integration — 2026-10-23 18:02 IST
- **Summary:** Team update: ENG-89048 awaiting product clarification; ENG-88232 blocked on workspace account; ENG-89662 in code review; spikes underway for Feedback and Recognition suggestions.

### 2026-10-23 — gmail
- **Who:** Anirudh Atole (via Jira)
- **Where:** [ENG-88232 thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879110609880643696)
- **Summary:** Google Meet transcript spike ENG-88232 moved In Progress → On Hold; research + offline POC done but not validated pending a Workspace test tenant.

### 2026-10-26 — slack
- **Who:** Nellie LeMonier (via Confluence comment notification)
- **Where:** [DM from Confluence bot](https://betterworks.slack.com/archives/D0B4QGQB0NL/p1792968754133289) — comment on "Meeting Intelligence Expansion: Phase 2 Roadmap Summary"
- **Summary:** Nellie challenged Phase 2 scope — asks whether Slack huddles/Jira "transcripts" belong in meeting intelligence at all; thinks they belong in a different layer (tags Lalit, cc Paul Agustin).

### 2026-10-26 — gmail
- **Who:** Tanveer Farooq / Lalit Maharana (Zoom AI summary)
- **Where:** [Meeting assets for Tanveer / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880105166062286348)
- **Summary:** App must be live for testing by November to clear Apple/Google store reviews before ~Dec 20 holiday shutdown; Google Meet tested, Teams not; feedback callback framework still required for discovery; Zoom intake sync stalled (Anuj cancelled Friday call).

### 2026-10-27 — gmail
- **Who:** Sagar Bhat / Lalit Maharana (Zoom AI summary)
- **Where:** [Meeting assets for Sagar / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880188548543723814)
- **Summary:** Confirmed transcript ingestion across Zoom, Teams and Google Meet should accept SRT/TXT/VTT/JSON/MD (issues mainly on Zoom; manual upload for Zoom clients); no apps live yet, backend work and demos in progress.

### 2026-10-27 — gmail
- **Who:** Anirudh Atole (Jira notification)
- **Where:** [ENG-88232 SPIKE: Google Meet Transcript Support](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879110609880643696)
- **Summary:** ENG-88232 moved On Hold → In Progress again.

### 2026-10-28 — slack
- **Who:** Lalit Maharana
- **Where:** #cs-team — 2026-10-27 20:53–20:58 IST
- **Summary:** Told CS that MS Teams + Google Meet transcript integrations are planned for winter; manual transcript/notes upload works today (Teams/Meet formats supported) and drives Recap/Prep/Recommendations; Zoom flows automatically once a participant connects.

### 2026-10-28 — slack
- **Who:** Hemant Kumar
- **Where:** #meeting-transcript-integration — 2026-10-28 12:00 IST
- **Summary:** EDA test setup for llm-engine done (running on rainforest); agreed with Rupesh that feedback-side event publisher needs 2 events (all status changes + separate delete), tracked in ENG-90049.

### 2026-10-28 — slack
- **Who:** Aakansha Srivastava
- **Where:** #pod-ai-platform — 2026-10-28 14:51 IST
- **Summary:** Meeting-transcript prompt is being touched for user_locale changes; asked Sagar/Hemant to review.

### 2026-10-28 — slack
- **Who:** Lalit Maharana → Tanveer Farooq
- **Where:** DM with Tanveer Farooq — 2026-10-28 11:52 IST
- **Summary:** Proposed a weekly "Meetings AI — Winter Release Update" format (overall RAG + per-source status for Google Meet ENG-88232 / MS Teams).

### 2026-10-28 — gmail
- **Who:** Lalit Maharana / Nellie LeMonier (Zoom AI summary)
- **Where:** [Meeting assets for Lalit / Nellie 1:1](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880215666751548542)
- **Summary:** Nellie wants winter scope frozen by end of week for marketing; Lalit to update meeting-transcripts Confluence (above/below line + Jira links), freeze conversation use cases with Neeraj, and position the product as usable without Zoom via manual notes upload.

### 2026-10-28 — gmail
- **Who:** Lalit Maharana / Tejas S (Zoom AI summary)
- **Where:** [Meeting assets for Tejas / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880274104302946721)
- **Summary:** Recognition spike done and in UI QA; request feedback next, give feedback blocked on event-processor spike, dev goals last; Teams/Meet spikes nearing close with testing via developer accounts (Teams org in Rainforest, Meet in Champagne), timeline to end of Nov.

### 2026-10-28 — gmail
- **Who:** Hemant Kumar (Jira notification)
- **Where:** [ENG-86326 Extract Developmental Signals from Meeting Transcripts](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879522551980134499)
- **Summary:** ENG-86326 sprint field updated (Sprint 296/297) and marked Ready to Pull Into Sprint.

### 2026-10-29 — slack
- **Who:** Hemant Kumar
- **Where:** #meeting-transcript-integration — 2026-10-28 19:27 IST
- **Summary:** Today's demo was cancelled because of an intermittent deployment issue on rainforest: recognition recommendations were not showing on meeting transcripts. A fix is in progress.

### 2026-10-29 — slack
- **Who:** Holly Wenneson / Maher Hanafi
- **Where:** #pluto_support — 2026-10-29 00:17–02:48 IST; DM with Holly — 2026-10-28 20:33 IST
- **Summary:** 1:1 Insights are not generating in the Pluto demo environment after a transcript upload. The error persists after fixing participant names (Maher asked whether the names match exactly). Holly asked Lalit for sample transcripts for demos.

### 2026-10-29 — slack
- **Who:** Holly Wenneson / Lalit Maharana
- **Where:** #product — 2026-10-29 03:09 IST (Lalit replied 12:05 IST)
- **Summary:** Lalit confirmed automated transcripts need the 1:1s calendar integration. The calendar event must carry the Zoom link, because the Zoom meeting ID is used to fetch the transcript.

### 2026-10-29 — slack
- **Who:** Lalit Maharana
- **Where:** #meeting-transcript-integration — 2026-10-29 12:46 IST
- **Summary:** Shared the specs for development-goal recommendations in meetings, including the UI story ENG-86328 (dev-goal rows in the Action Items AI suggestion card). Asked Hemant, Sagar, Anuj, Hiten and Anirudh to align on the approach in Monday's call.

### 2026-10-29 — gmail
- **Who:** Nellie LeMonier / Tejas S (Jira notifications)
- **Where:** [ENG-89277 Scope recap and recommendations endpoint to meeting participants only](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878852837922124593)
- **Summary:** ENG-89277 passed QA and Product Acceptance and was resolved Done. It is a backend-only change, so it is excluded from release notes.

### 2026-10-29 — gmail
- **Who:** Lalit Maharana / Harshini Vijay (Zoom AI summary)
- **Where:** [Meeting assets for Harshini / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880362131060317457)
- **Summary:** Proposed "develop skill" as the single entry point for development goals: it opens the create drawer and the backend adds the skill to the profile. Feedback and recognition are done and dev goals are the last item. The email preview is OK apart from removing the plain-text preview. The Teams/Meet settings pages wait on Anirudh's spike.

### 2026-10-29 — gmail
- **Who:** Tanveer Farooq (calendar)
- **Where:** [Updated invitation: Demo | Meeting Transcript](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880301658093449739)
- **Summary:** The Meeting Transcript demo was rescheduled to Tue Nov 3, 7:30–8:00 PM IST for the cross-pod team, including Nellie.

### 2026-10-30 — gmail
- **Who:** Anirudh Atole (Jira mention; cc Lalit, Tanveer, Anuj)
- **Where:** [ENG-88232 SPIKE: Google Meet Transcript Support](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879750875528337277)
- **Summary:** The Google Meet spike is now unblocked. It ran on a real Workspace test tenant (bw-meet-test.com), and a Meet transcript reached the local 1:1 Transcripts tab end to end with the existing WebVTT validator. Open questions need Product and Legal: merge or keep separate when a meeting has multiple transcripts, which auth model to use (delegation, Marketplace, calendar sign-in, or per-user OAuth), polling vs. Pub/Sub, how many customers use Meet, and Legal review of Google's user-data policy.

### 2026-10-30 — slack
- **Who:** Holly Wenneson
- **Where:** #pluto_support — 2026-10-29 19:31 IST
- **Summary:** 1:1 Insights in the Pluto demo environment now say "not enough data" instead of erroring, which is progress. Only one transcript has been uploaded so far.

### 2026-10-30 — slack
- **Who:** JIRA Nudge Bot
- **Where:** #meetings-nudges — 2026-10-30 09:30 IST
- **Summary:** ENG-86356 (Spike: auto-triggering inference in meetings, Anuj Pancholi) has been in Code Review for 16 working days (meetings-api PR #450 still open). Two Meetings items are also waiting on Product Acceptance.

### 2026-11-02 — slack
- **Who:** Hemant Kumar
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1793613862416459)
- **Summary:** Meetings-transcript open branch deployed to Rainforest for tomorrow's demo; Meetings team building UI against that BE — asks not to merge or revert without notice.

### 2026-11-02 — slack
- **Who:** Hiten Khuman
- **Where:** [DM Lalit/Hiten](https://betterworks.slack.com/archives/D0BGD1M4RL5/p1793596548392789)
- **Summary:** Requests ENG-89280 (Fetching On Demand Transcript) be split into separate FE and BE tickets so reports stay unaffected (agreed with Tanveer) — needs Lalit's action.

### 2026-11-02 — slack
- **Who:** JIRA Nudge Bot
- **Where:** [#meetings-nudges](https://betterworks.slack.com/archives/C0CB72D60Q2/p1793592043369219)
- **Summary:** ENG-89001 (Meetings Transcripts duplicate error when transcript not visible) waiting 5wd on Product Acceptance; ENG-86356 spike (auto-triggering inference in meetings, meetings-api #450) 17wd in code review.

### 2026-11-02 — gmail
- **Who:** Zoom AI summary — Lalit, Anirudh Atole, Anuj Pancholi, Danish Sharma
- **Where:** [Meeting assets: Google Meet POC & Next steps](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880747821462297026)
- **Summary:** Google Meet transcript POC: marketplace-app admin flow preferred; per-user PubSub subscriptions (7-day lifecycle) judged unscalable → short polling / hybrid CDC + scheduler refresh under review with Pankaj/IEC; OAuth via Authent Proxy; Lalit to schedule follow-up with Pankaj.

### 2026-11-10 — gmail
- **Who:** Tanveer Farooq
- **Where:** [Updated invitation: Demo | Meeting Transcript](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881450878986000296)
- **Summary:** Meeting Transcript demo scheduled Wed Nov 11, 8:30–9:00 PM IST with the full pipeline team (Sagar, Hemant, Anuj, Danish, Pankaj, Tejas, Jason Z, Nellie; Varnika cc'd).

### 2026-11-11 — slack
- **Who:** JIRA Nudge Bot
- **Where:** #meetings-nudges — 2026-11-11 09:30 IST
- **Summary:** 9 Meetings items need attention; ENG-86356 spike (auto-triggering inference in meetings, meetings-api #450, Anuj Pancholi) is now 24 working days in code review.

### 2026-11-11 — gmail
- **Who:** Zoom AI summary — Lalit, Nellie LeMonier
- **Where:** [Meeting assets: Lalit / Nellie 1:1 (Nov 10)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881487659958468488)
- **Summary:** Transcript docs done; Mary and Molly emailed CSMs about the manual-upload path and training was updated. Lalit will ask them to pitch it again at the next monthly enablement session. Teams and Google Meet positioning updates are coming.

### 2026-11-12 — slack
- **Who:** Nellie LeMonier
- **Where:** [Group DM (Nellie, Tanveer, Sriram, Lalit)](https://betterworks.slack.com/archives/C0CHT48TJRE/p1794450600689299?thread_ts=1794450600.689299&cid=C0CHT48TJRE)
- **Summary:** Transcript sync was cancelled. Nellie reviewed Lalit's Winter scope Confluence page and asked Tanveer for the target sprint of each remaining feature and any risk to the Dec 9 code freeze (descoping may need a change request). She also asked for a weekly Friday status post in #meeting-transcript-integration.

### 2026-11-12 — slack
- **Who:** Tanveer Farooq
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1794477398465949)
- **Summary:** Winter status: Google Meet and Teams POCs are done, and Teams architecture comes first, with a task breakdown and estimates due next week. Recognition is done and Give Feedback is on track. Development goals have not started and might be at risk while Hiten is on leave this week.

### 2026-11-16 — slack
- **Who:** Anuj Pancholi (follow-up from Lalit Maharana)
- **Where:** [Group DM — JB, Tanveer, Anuj, Lalit, Hiten, Anirudh](https://betterworks.slack.com/archives/C0CHK205LBZ/p1794810334448939)
- **Summary:** Anuj asked JB who in App Platform owns webhook-gw. The MS Teams provider integration needs architectural changes there. He also asked whether to change the current webhook-gw or wait for the new Bento-based service. Lalit added the topic to today's weekly demo call, for about 10 minutes after the demos.

### 2026-11-16 — gmail
- **Who:** Hemant Kumar (GitHub)
- **Where:** [llm-engine PR #695 — feedback/recognition signals as recommendation cards with transcript evidence](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880729878336481537)
- **Summary:** Hemant pushed a lint fix and merged main into PR #695 (ENG-83324/ENG-83325). Sagar approved it earlier, pending the merge-conflict fixes, so the PR is close to merging.

### 2026-11-17 — slack
- **Who:** Lalit Maharana
- **Where:** [Group DM "temp-MSTeams-Webhook-gw" — JB, Tanveer, Aleksandr, Anuj, Nellie, Lalit, Hiten, Anirudh](https://betterworks.slack.com/archives/C0CHK205LBZ/p1794839825577099)
- **Summary:** Lalit moved the webhook-gw discussion to a call on 17 Nov. He said the spike was done and that Anirudh had drafted the required changes under ENG-86306 (Native MS Teams transcript retrieval via Graph API).

### 2026-11-17 — slack
- **Who:** Anirudh Atole
- **Where:** [Group DM "temp-MSTeams-Webhook-gw"](https://betterworks.slack.com/archives/C0CHK205LBZ/p1794841456846359)
- **Summary:** Anirudh shared two artifacts. One sets out who should own webhook subscription management, and the other proposes changes to webhook-gw.

### 2026-11-17 — slack
- **Who:** Aleksandr Riazanov
- **Where:** [Group DM "temp-MSTeams-Webhook-gw"](https://betterworks.slack.com/archives/C0CHK205LBZ/p1794847759959249)
- **Summary:** Aleksandr noted that the 13 Oct spike chose short polling for Teams (meetings-api polls Graph via authn-proxy, plus a nightly sweep), so webhook-gw isn't needed. If polling stays, the Bento migration question goes away and the App Platform call may not be needed.

### 2026-11-17 — slack
- **Who:** Nellie LeMonier
- **Where:** [Group DM "temp-MSTeams-Webhook-gw"](https://betterworks.slack.com/archives/C0CHK205LBZ/p1794851397882409)
- **Summary:** Nellie said App Platform is building a Bento-based webhook engine in Spring, led by Alex, and would rather not grow today's webhook-gw for one integration. She asked the team to settle whether Teams uses polling (13 Oct POC) or webhooks (13 Nov doc), whether Google Meet is in Winter scope, and exactly what they need from App Platform and by when.

### 2026-11-17 — slack
- **Who:** Anuj Pancholi
- **Where:** [Group DM "temp-MSTeams-Webhook-gw"](https://betterworks.slack.com/archives/C0CHK205LBZ/p1794893857098759)
- **Summary:** The team prefers webhooks over polling for both MS Teams and Google Meet, because polling means many API calls and edge-case bugs. Anuj listed three open questions for App Platform: (1) change the current webhook-gw now, or wait for the Bento engine and risk being blocked? (2) who owns adding OIDC auth to inbound webhooks? (3) should Teams/Meet subscriptions, which expire, be created and renewed in meetings-api or in the webhook engine?

### 2026-11-17 — slack
- **Who:** Hiten Khuman
- **Where:** [#meeting-transcript-integration — Phase 2 feature-flag thread](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1794893703163369?thread_ts=1794840650.116639&cid=C0ACYVAG5A8)
- **Summary:** In reply to Lalit's request under ENG-83323, Hiten listed the Phase 2 feature flags: give/request feedback suggestions, recognition recommendation, transcript error alerts, calendar relink, meeting list optimization and meetings home. Two Phase 1.5 flags are still off in production: ENG-87562_zoom_connection and ENG-86526_meetings_ai_insights_trigger_updates.

### 2026-11-17 — gmail
- **Who:** Anirudh Atole (Jira)
- **Where:** [ENG-88232 SPIKE: Google Meet Transcript Support](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879750875528337277)
- **Summary:** Anirudh mentioned Lalit on the Google Meet transcript spike and linked a Claude artifact, probably the Meet approach write-up that goes with the webhook-gw discussion.

### 2026-11-17 — gmail
- **Who:** Paul Agustin (Jira)
- **Where:** [ENG-88232](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879110609880643696) · [ENG-89633 Reconciliation of meetings to match available transcripts](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880791610923687514)
- **Summary:** In sprint housekeeping, Paul carried ENG-88232 (Google Meet spike, now in its 4th sprint, 296–299) and ENG-89633 (transcript reconciliation edge cases) over into Sprint 299.

### 2026-11-18 — slack
- **Who:** Cristina Madrigal (with Holly Wenneson, Nellie LeMonier)
- **Where:** [#product — DFA transcription opt-out thread](https://betterworks.slack.com/archives/C033TEH2T/p1794929794531329?thread_ts=1794929794.531329&cid=C033TEH2T)
- **Summary:** DFA calls transcripts high risk: their policy turns transcription off, and stored transcripts become discoverable records. CS asked whether 1:1 transcription can be turned off for one org. Holly said the transcript section shows even without AI 1:1 Insights. Nellie said transcripts only switch on with opt-in, suspects a flag is on by mistake, and asked for a screenshot.

### 2026-11-18 — slack
- **Who:** Paul Agustin
- **Where:** [#product — DFA thread follow-up](https://betterworks.slack.com/archives/C033TEH2T/p1794957057353019?thread_ts=1794929794.531329&cid=C033TEH2T)
- **Summary:** No admin setting exists. Two levers: the ENG-83000_meetings_transcript_manual_upload flag hides the Transcripts tab (UI only; the upload API ignores it), and Zoom transcripts only arrive if the org connects Zoom. Still open: can the flag be set for DFA alone, and what happens to stored transcripts? Paul asked Nellie to confirm. This is a gap in Phase 1 governance controls.

### 2026-11-18 — slack
- **Who:** Hiten Khuman
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1794987926103749?thread_ts=1794986360.429829&cid=C0ACYVAG5A8)
- **Summary:** Hiten commented on the "Create Developmental Goal without Skill" recommendation, because the spike only covered "Define Own Learning Commitment". He needs clarity on how "Choose a Course from Learning Source" should work if it is in scope.

### 2026-11-18 — gmail
- **Who:** Zoom AI summary (Lalit, Tanveer, Hiten, Anuj, Anirudh, JB, Aleksandr)
- **Where:** [Meeting assets — MS Teams <> Webhook-gw (17 Nov)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882123043635082323)
- **Summary:** Decision: as a stopgap, the Teams/Meet subscription handler goes in meetings-api, with only small webhook-gw changes reviewed by Integrations or Danish. Everything moves to App Platform's new webhook engine in Spring. Anuj owns the PRs. Lalit owes a check on whether MS Teams can leave the Winter commit and whether CS/business can accept a delay.

### 2026-11-18 — gmail
- **Who:** Anirudh Atole (Jira)
- **Where:** [ENG-86306 Spike: Native MS Teams transcript retrieval via Graph API](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1875946699957757649)
- **Summary:** Anirudh posted the Teams transcript flow diagram on the spike ticket ahead of the webhook-gw call.

### 2026-11-19 — slack
- **Who:** Anirudh Atole
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1795074336962629)
- **Summary:** As agreed on the webhook-gw call, Anirudh shared the flow diagram and a comparison of the short-polling approach for the MS Teams transcript flow.

### 2026-11-19 — gmail
- **Who:** Rinku Ravi (Jira)
- **Where:** [ENG-89529 Integration changes for on-demand meeting transcript from Zoom](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882274859979909380)
- **Summary:** Rinku told Lalit that Danish is busy with Career Path work for the Winter release and may not have time for ENG-89529. The on-demand Zoom transcript integration work needs another owner.

### 2026-11-19 — gmail
- **Who:** Hemant Kumar / Tejas S (GitHub)
- **Where:** [llm-engine PR #695 — feedback/recognition signals as recommendation cards with transcript evidence](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880729878336481537)
- **Summary:** Tejas approved PR #695 (ENG-83324/ENG-83325) and it was merged into main. Feedback and recognition recommendation cards with transcript evidence are now in llm-engine.

### 2026-11-20 — gmail
- **Who:** Zoom AI summary (Lalit, Paul Agustin)
- **Where:** [Meeting assets — Paul / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882383804339849334)
- **Summary:** Lalit said the conversation-intelligence recognition and feedback recommendations are in QA and will reach Rainforest soon. Ankit (AI pod) is slated to pick up recaps, but that work has not started.

### 2026-11-23 — slack
- **Who:** Hiten Khuman
- **Where:** #pod-meetings — 2026-11-23 10:41 IST
- **Summary:** Hiten skipped scrum but said he is still working on the transcript features, with no update on the Meetings side.

### 2026-11-24 — slack
- **Who:** Hiten Khuman
- **Where:** [#meeting-transcript-integration](https://betterworks.slack.com/archives/C0ACYVAG5A8/p1795441989702979) — 2026-11-23 19:23 IST
- **Summary:** After the call with Pankaj, the team chose short polling for MS Teams transcripts instead of waiting for webhook-gateway changes. The plan polls only recently ended meetings for orgs with Teams enabled, no more often than every 15 minutes. The scheduled job writes to an outbox and emits CDC/EDA events, and workers do the API calls. 1:1s are ingested only if at least one participant consented. Rate-limit capacity for large tenants still needs to be checked. Anirudh starts on the authn-proxy changes first.

### 2026-11-24 — slack
- **Who:** Anirudh Atole
- **Where:** [DM with Lalit](https://betterworks.slack.com/archives/D0BSA2Q57TM/p1795500891177069) — 2026-11-24 11:44 IST
- **Summary:** Anirudh asked Lalit to create two Jira tickets for MS Teams transcripts and was unsure which epic they belong to. Ticket 1 is a new read-only `teams` provider in authn-proxy (admin consent, tenant binding, 404/429 not counted as failures, public route closed). Ticket 2 has meetings-api call it over the internal network as the org system user. Ticket 1 can ship first.

### 2026-11-24 — gmail
- **Who:** Automation for Jira
- **Where:** [ENG-83323 AI Signal Extraction Phase 2](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1874127273055688357)
- **Summary:** ENG-83323 (Phase 2 epic) story points rose from 55 to 57. That makes three increases since 6 Nov (51 → 53 → 55 → 57), so scope is still growing.

### 2026-11-25 — slack
- **Who:** Cristina Madrigal, Holly Wenneson, Nellie LeMonier
- **Where:** [#product](https://betterworks.slack.com/archives/C033TEH2T/p1795537725167789?thread_ts=1794929794.531329&cid=C033TEH2T) — 2026-11-24 20:48–22:44 IST
- **Summary:** Dairy Farmers of America (DFA) asked to remove the 1:1 Transcripts tab. Nellie said it is controlled by the `ENG-83000_meetings_transcript_manual_upload` flag and asked whether it should be opt-in or opt-out. CS asked to turn it off for both DFA NextGen orgs (1587, 500001523). Holly noted the tab also shows in production for Medical Solutions even with AI Meeting Insights off. The open question is still whether the default should be opt-in or opt-out.

### 2026-11-25 — gmail
- **Who:** Tanveer Farooq (via Jira)
- **Where:** [ENG-91600](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813575216937660) / [ENG-91601](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813552846277787)
- **Summary:** The two MS Teams transcript tickets Anirudh asked for now exist and are in Sprint 299: ENG-91600 adds a Teams provider to authn-proxy, and ENG-91601 has meetings-api call it. This clears yesterday's blocker.

### 2026-11-25 — gmail
- **Who:** Automation for Jira
- **Where:** [ENG-83323 AI Signal Extraction Phase 2](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1874127273055688357)
- **Summary:** ENG-83323 story points rose again from 57 to 59. That is the fourth increase since 6 Nov (51 → 53 → 55 → 57 → 59), so scope is still growing.

### 2026-11-25 — gmail
- **Who:** Tanveer Farooq
- **Where:** Calendar update — "Demo | Meeting Transcript"
- **Summary:** The biweekly Meeting Transcript demo series moved from 19:30 to 20:30–21:00 IST on Wednesdays. The old series ended on 24 Nov.

### 2026-11-26 — slack
- **Who:** Lalit Maharana
- **Where:** https://betterworks.slack.com/archives/C0B3H64PJ93/p1795664989735509
- **Summary:** Lalit sent Jason Zhang the Conversational Intelligence app URLs: the meetings list, archived meetings, a series page with prep/transcript/recap, and admin meeting settings. This closes the overdue "send Jay-Z the app URLs" item.

### 2026-11-26 — slack
- **Who:** JIRA Nudge Bot
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1795665625844569
- **Summary:** ENG-88232, the Google Meet transcript spike (Anirudh), is still in Product Acceptance at 20 working days. ENG-90334, the Give Feedback recommendation cards (Hiten), is Ready for QA at 4 working days. ENG-86356, the auto-triggering inference spike, is still On Hold.

### 2026-11-26 — gmail
- **Who:** Anirudh Atole (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813575216937660
- **Summary:** ENG-91600, the Teams provider in authn-proxy, was estimated at 3 story points on 25 Nov (09:46 PT).

### 2026-11-26 — gmail
- **Who:** Automation for Jira
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1874127273055688357
- **Summary:** The Phase 2 epic ENG-83323 got another automation update right after ENG-91600 was pointed, on 25 Nov at 09:46 PT. The new value isn't visible, but the epic's points have likely risen again from 59.

### 2026-11-26 — gmail
- **Who:** Hiten Khuman (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882831538402776251
- **Summary:** ENG-91493 (FE: Meetings AI Recommendations, add skill and create Development Goal) was assigned to Hiten, added to Sprint 299 with a feature flag, and moved from Ready for Development to In Progress.

### 2026-11-27 — slack
- **Who:** Anirudh Atole
- **Where:** https://betterworks.slack.com/archives/C04011PT0NQ/p1795783705504769
- **Summary:** Anirudh asked #pod-integrations for reviewers on authn-proxy PR #135, the Microsoft Teams transcript provider (ENG-91600).

### 2026-11-27 — gmail
- **Who:** Anirudh Atole (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813575216937660
- **Summary:** ENG-91600 (Teams transcript provider in authn-proxy) moved from In Progress to Code Review at 05:06 PT on 27 Nov.

### 2026-11-27 — gmail
- **Who:** Hemant Kumar (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882981233480618986
- **Summary:** ENG-86326 (extract developmental signals from meeting transcripts) was carried into Sprint 299 and moved from Ready for Development to In Progress.

### 2026-11-27 — gmail
- **Who:** Automation for Jira
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1874127273055688357
- **Summary:** The Phase 2 epic ENG-83323 (Conversation Intelligence expansion) grew from 62 to 67 story points. Scope keeps rising (it was 59 on 25 Nov).

### 2026-11-30 — slack
- **Who:** Anirudh Atole
- **Where:** https://betterworks.slack.com/archives/D0BSA2Q57TM/p1796024065656409
- **Summary:** Anirudh asked Lalit in a DM to do product acceptance on ENG-88232 (SPIKE: Google Meet Transcript Support) and ENG-89048 (missing calendar/Zoom icon bug). The nudge bot shows ENG-88232 has been waiting 22 working days.

### 2026-11-30 — gmail
- **Who:** Anirudh Atole (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813552846277787
- **Summary:** Anirudh moved ENG-91601 (Teams transcripts: call the Teams provider from meetings-api) from Draft to On Hold and then to In Progress. It is the downstream half of ENG-91600, which is in Code Review.

### 2026-12-01 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813575216937660
- **Summary:** Eden carried ENG-91600 (Teams transcript provider in authn-proxy) over into Sprint 300. It is still not merged, and Anirudh is on PTO 2–4 Dec.

### 2026-12-01 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813552846277787
- **Summary:** Eden carried ENG-91601 (call the Teams provider from meetings-api) over into Sprint 300, along with its upstream ENG-91600.

### 2026-12-01 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882981233480618986
- **Summary:** Eden carried ENG-86326 (extract developmental signals from meeting transcripts) into Sprint 300. This is its third sprint, after 296 and 299.

### 2026-12-01 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880791610923687514
- **Summary:** Eden carried ENG-89633 (reconcile meetings with the available transcripts for edge cases) into Sprint 300. This is its third sprint, after 298 and 299.

### 2026-12-04 — gmail
- **Who:** Zoom (no-reply)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883627028683779164
- **Summary:** Zoom notes are ready for "Project Plan | Meeting Transcript" (4 Dec, 12:00 IST). The email has no AI summary, only a link to My Notes, so run /meeting-debrief to capture what was decided.

### 2026-12-09 — slack
- **Who:** Hemant Kumar
- **Where:** https://betterworks.slack.com/archives/C04N1P7N1PT/p1796810833764909
- **Summary:** Hemant asked for review of llm-engine PR #795. It deploys a meeting-transcript fix to Rainforest.

### 2026-12-09 — slack
- **Who:** Dori Tucker
- **Where:** https://betterworks.slack.com/archives/C0CKK5ZG546/p1796745912244379
- **Summary:** In #oppty-duckcreek, Dori listed what the Duck Creek deal asks for: 1:1 integrations with MS Teams and Zoom transcripts, MCP, Outlook calendar, BetterAI and Performance Summary. This is deal demand for transcripts.

### 2026-12-09 — gmail
- **Who:** Hemant Kumar (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882981233480618986
- **Summary:** Hemant moved ENG-86326 (extract developmental signals from meeting transcripts) from In Progress to Code Review and set it to 5 points.

### 2026-12-09 — gmail
- **Who:** Zoom AI summary (Lalit / Nellie 1:1, 8 Dec)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884071690178166044
- **Summary:** Signals are nearly done. They go to Rainforest this week and to Champagne and Pratt next week, and MS Teams is set for 12 Jan. Teams account access is still blocked because Rinku is out, so Lalit will chase the meetings-team admins and Nellie will check her Entra admin account.

### 2026-12-10 — slack
- **Who:** Harshini Vijay, Hiten Khuman
- **Where:** https://betterworks.slack.com/archives/C0BM2R0SM2B/p1796895905850799
- **Summary:** Harshini drafted the confirmation text for switching the preferred conferencing provider: MS Teams replaces Zoom for all 1:1s, and users who haven't consented will be prompted the next time they open 1:1s so they start getting Teams transcripts. Hiten said the same prompt applies when switching from Teams back to Zoom.

### 2026-12-10 — gmail
- **Who:** Hiten Khuman (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884176194392828289
- **Summary:** ENG-92067 (MS Teams integration card and auth flow) was rescoped after a design and tech review. Connected-by info, the setup-guide link and the preferred-provider info come off the card. The two setup steps (Transcript API, Access Policy) and their PowerShell commands stay visible. Setup errors become one generic warning. Per-step error indicators are deprioritized, and the Meetings team owns the frontend.

### 2026-12-11 — slack
- **Who:** Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C0ACYVAG5A8/p1796927863369719?thread_ts=1796927863.369719&cid=C0ACYVAG5A8
- **Summary:** Nellie reviewed the MS Teams designs and ENG-91997 and asked four things. Hide the preferred-provider dropdown for single-provider orgs. Agree a plan for "connected but not preferred". Design the state where the preferred provider is disconnected (no auto-promote, per the 3 Dec scrum). Decide whether two Teams cards will confuse admins.

### 2026-12-11 — slack
- **Who:** Harshini Vijay
- **Where:** https://betterworks.slack.com/archives/C0ACYVAG5A8/p1796933643307269?thread_ts=1796927863.369719&cid=C0ACYVAG5A8
- **Summary:** Harshini replied to Nellie with the design rationale. The "connected but not preferred" design was archived after a technical discussion. Whether to keep two Teams cards or merge them is a Product decision. She asked Lalit to confirm any changes to the agreed scope and asked Engineering to explain the technical decisions.

### 2026-12-11 — slack
- **Who:** Harshini Vijay
- **Where:** https://betterworks.slack.com/archives/C0ACYVAG5A8/p1796978576842759
- **Summary:** After today's scrum, Harshini posted design updates. The Teams cards are renamed "Microsoft Teams – Betterworks Bot" and "Microsoft Teams – Meeting Transcripts". The preferred-provider setting is hidden unless two or more providers are enabled. The success toast links to the preferred-provider setting, and the incomplete-setup message for Teams is updated. Lalit, Hiten and Anirudh are asked to review.

### 2026-12-11 — slack
- **Who:** Tanveer Farooq
- **Where:** https://betterworks.slack.com/archives/C0ACYVAG5A8/p1796986578067739
- **Summary:** In the winter release status, Recognition is done, while Give Feedback and Development goals are on track. MS Teams is on track for 10 Jan, with backend in code review and frontend not started. **The Zoom app was rejected from the Zoom Marketplace, so customers can't use it until it is approved** (details in #temp-zoom-app-review-results).

### 2026-12-11 — gmail
- **Who:** Hiten Khuman (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884258316670498142
- **Summary:** Hiten put ENG-92068 (preferred conferencing provider setting) on hold pending confirmation, then posted the post-scrum rules. The setting is hidden when no provider is active, or when one is active and already preferred. The first provider connected is auto-preferred, and a disconnected preferred provider is never auto-replaced. Teams can be selected once connected, even before setup is done. Switching to Teams shows a warning that the old provider's transcripts stop immediately.

### 2026-12-11 — gmail
- **Who:** Hiten Khuman (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884176194392828289
- **Summary:** Hiten updated ENG-92067 after the scrum. The Zoom integration titles are split into bot and transcripts. The success toast links to the preferred-provider settings only when an additional provider is connected. Preferred-provider management stays off the Integrations page, and guidance moves into support docs.

### 2026-12-11 — gmail
- **Who:** Anirudh Atole (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883894198577279590
- **Summary:** Anirudh moved ENG-92022 (MS Teams transcript short-polling worker, consumer and shared ingestion flow) from Ready for Development to In Progress.

### 2026-12-11 — gmail
- **Who:** Nellie LeMonier (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883519209653835656
- **Summary:** On ENG-89246 (Meetings MCP Phase 0, insight scoping), Nellie asked Anuj and Hemant to decide whether to enforce caller scoping by policy or by guards, and whether a JWT user token is used. This follows up the open AC item for Lalit to confirm the intended callers of /meetings/actions/process.

### 2026-12-11 — gmail
- **Who:** Zoom (meeting assets)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884262933764314149
- **Summary:** "Project Plan | Meeting Transcript" was held 11 Dec at 12:00. Only My Notes were produced and there is no AI summary in the email, so review in Zoom if needed.

### 2026-12-15 — gmail
- **Who:** Zoom (meeting assets)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884625012912437623
- **Summary:** "Project Plan | Meeting Transcript" was held 15 Dec at 12:00. Only My Notes were produced and there is no AI summary in the email, so review in Zoom if needed.

### 2026-12-15 — gmail
- **Who:** Zoom (meeting assets)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884626367533492023
- **Summary:** "Sagar / Lalit" was held 15 Dec at 12:31 (the slot for settling the recap/prep key data fields). Only My Notes were produced, with no AI summary, so the outcome needs a manual debrief.

### 2026-12-15 — gmail
- **Who:** Nellie LeMonier (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882981233480618986
- **Summary:** On ENG-86326 (extract developmental signals from meeting transcripts), Nellie set "Include in Release Notes?" to No because the feature is behind a feature flag.

### 2026-12-15 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813575216937660
- **Summary:** The Teams transcript stories ENG-91600 (authn-proxy provider) and ENG-91601 (meetings-api calls the Teams provider), plus ENG-89633 (reconcile meetings with transcripts), rolled over again into Sprint 301. ENG-91600 has sat in Code Review since early December.

### 2026-12-18 — slack
- **Who:** Nellie LeMonier
- **Where:** #meeting-transcript-integration (Slack, 2026-12-18 13:17 IST)
- **Summary:** Nellie found that Zoom 1:1s ending before their scheduled end send the transcript immediately, so the meeting isn't yet "completed" and only the recap is generated; recommendations (action items, topics, goal updates) never run.

### 2026-12-18 — slack
- **Who:** Hiten Khuman
- **Where:** #meeting-transcript-integration (Slack, 2026-12-18 13:31 IST)
- **Summary:** Hiten's initial read of the early-end issue: the Zoom webhook ingests the transcript and triggers all three insights (Prep, Recap, Recommendations), and a meetings-api bug fix (PR #451) touched this path; investigation ongoing.

### 2026-12-18 — slack
- **Who:** Hiten Khuman
- **Where:** #pod-integrations (Slack, 2026-12-18 18:23 IST)
- **Summary:** Hiten raised haven PR #7689 adding MS Teams integration for Meetings Transcripts and asked for reviews.

### 2026-12-17 — slack
- **Who:** Nellie LeMonier
- **Where:** DM with Nellie and Lalit (Slack, 2026-12-17 23:25 IST)
- **Summary:** Nellie reviewed the Zoom Early Access page and flagged quick fixes (blank nominations deadline, name the Meetings Insights PM, no install-window dates).

### 2026-12-18 — gmail
- **Who:** Hiten Khuman (Jira), Harshini Vijay (Figma)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884176194392828289
- **Summary:** ENG-92067 (haven MS Teams integration card and auth flow) moved to Code Review on 12-18, and ENG-91600 (Teams provider in authn-proxy) moved to Ready For QA. Harshini approved the step-4 provider-choice copy in the "Meetings AI (MS teams)" Figma, pending Lalit's OK.

### 2026-12-21 — gmail
- **Who:** Hiten Khuman (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885165047578589228
- **Summary:** ENG-92088 (haven MS Teams transcript states, wording and toast messages) was estimated at 1 point, got a scope-note comment on current limitations, and moved to Draft Ready for Refinement on 12-21.

### 2026-12-21 — gmail
- **Who:** Hiten Khuman (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883894198577279590
- **Summary:** ENG-92022 (Meetings API MS Teams transcript short-polling worker and ingestion flow) was added to Sprint 301 on 12-21.

### 2026-12-22 — gmail
- **Who:** Hiten Khuman (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885253853498648177
- **Summary:** ENG-92088: Hiten asked Lalit to review MS Teams source labels, polling states and failure alerts (proceeding with them meanwhile); 12:18 UTC follow-up: per Anirudh Atole, a transcript may arrive up to 1 hour late despite 5-min polling, so product needs to pick wording for cases 1–3 (Option A recommended) and approve case 4 behavior.

### 2026-12-22 — gmail
- **Who:** Hemant Kumar (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885242427627911857
- **Summary:** ENG-92663: delete + re-upload of a transcript replaces pending cards but keeps acted-on ones (dismissed dev goals don't return across the 1:1 series); confirmed with product in 21 Dec scrum as expected behavior.

### 2026-12-22 — gmail
- **Who:** Hiten Khuman (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884176194392828289
- **Summary:** ENG-92067: cannot be QA'd until the authnproxy backend work has its RF deployment (release haven_v1.4040.0; Satish Tripathi assigned as tester).

### 2026-12-22 — gmail
- **Who:** Hemant Kumar (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882981233480618986
- **Summary:** ENG-86326 (Extract Developmental Signals from Meeting Transcripts) moved from Code Review to Ready For QA.

### 2026-12-22 — gmail
- **Who:** Anirudh Atole (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883894198577279590
- **Summary:** ENG-92022 (MS Teams transcript short-polling worker and ingestion flow) moved from In Progress to Code Review.

### 2026-12-22 — slack
- **Who:** Hiten Khuman
- **Where:** https://betterworks.slack.com/archives/C0ACYVAG5A8/p1797928834696159
- **Summary:** Listed MS Teams feature flags (ENG-92067, ENG-92068, ENG-92050) plus required existing flags; proposes a cleanup ticket once Phase 1 is rolled out.

### 2026-12-23 — slack
- **Who:** Lalit Maharana
- **Where:** https://betterworks.slack.com/archives/C0CUWNCFHAR/p1798006589243469
- **Summary:** Phase 2 update to Misha McPherson and Mary Makris: MS Teams delayed to Jan 19 (Aha updated); Recognition, Feedback and Development goal signals done; Zoom transcript app in early access (~10 seats), not yet public because of Zoom dependencies.

### 2026-12-23 — gmail
- **Who:** Zoom (Lalit / Nellie 1:1 summary, 12-22)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885292813632602634
- **Summary:** MS Teams testing moves to after the holidays, about a one-week delay. Teams access uses Graph APIs with an Entra account (no app approval needed); more test users still needed.

### 2026-12-23 — gmail
- **Who:** Hiten Khuman (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885253853498648177
- **Summary:** ENG-92088 (12-23): per scrum, no transcript-delay messaging will be shown to end users; wording stays as is. This closes the 12-22 delay-wording proposal (cases 1-4).

### 2026-12-23 — gmail
- **Who:** Hiten Khuman (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885165047578589228
- **Summary:** ENG-92088 moved to On Hold (12-23) while the related backend ticket is reviewed. Comment: Lalit will confirm wording for the error cases.

### 2026-12-23 — slack
- **Who:** JIRA Nudge Bot (#eng-releasemgmt)
- **Where:** https://betterworks.slack.com/archives/C43EBBLCV/p1798018549709549
- **Summary:** Haven v1.4016.0 → v1.4044.0 production release includes ENG-92067 MS Teams integration card and auth flow (flag ENG-92067_meetings_teams_transcript_integration).

### 2026-12-23 — slack
- **Who:** Jira (DM to Lalit)
- **Where:** https://betterworks.slack.com/archives/D0B1G8KS59U/p1798018704360869
- **Summary:** ENG-92067 (MS Teams integration card and auth) moved Ready For QA → In QA on 12-23.

### 2026-12-24 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798084844713389
- **Summary:** MS Teams work: ENG-92022 (short-polling worker, Anirudh Atole) in Code Review with meetings-api #498 open; Hiten Khuman's Haven Teams tickets ENG-92068/92050/92070/92066 in Ready for QA; ENG-91836 (info-message position bug) On Hold.

### 2026-12-24 — gmail
- **Who:** Anuj Pancholi
- **Where:** https://mail.google.com/mail/#all/thread-f:1884805525943220978
- **Summary:** Zoom prod app approval: added a second Zoom contact to the thread, quoting Zoom's earlier go-ahead to submit the application with a note; the message does not say whether it has been resubmitted.

### 2026-12-25 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798171218714619
- **Summary:** MS Teams status unchanged from 12-24: ENG-92022 (short-polling worker) in Code Review with meetings-api #498 and haven #7708 open; ENG-92068/92050/92070/92066 in Ready for QA; ENG-91836 On Hold.

### 2026-12-25 — gmail
- **Who:** Jira (weekly update to Lalit)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885510627862724517
- **Summary:** Digest lists a comment by Anirudh Atole on ENG-91836 (about 2 days old) that mentions Lalit with a Meetings Figma link; the preview is cut off before the full question.

### 2026-12-28 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798430449326219
- **Summary:** MS Teams work: ENG-92022 (short-polling worker) still in Code Review (meetings-api #498 and haven #7708 open); ENG-92067 In QA; ENG-92068/92050/92070/92066 in Ready for QA; ENG-92088 (transcript states and wording) and ENG-91836 On Hold.

### 2026-12-29 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798516829242809
- **Summary:** MS Teams work: ENG-92022 (short-polling worker) still in Code Review (haven #7708 and meetings-api #498 open); ENG-92067 In QA; ENG-92068/92050/92070/92066 in Ready for QA; ENG-92088 (transcript states and wording) and ENG-91836 On Hold.

### 2026-12-29 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885165047578589228
- **Summary:** ENG-92088 (MS Teams transcript states, wording and toast messages) rolled over from Sprint 301 into Sprint 302.

### 2026-12-29 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883894198577279590
- **Summary:** ENG-92022 (MS Teams transcript short-polling worker) rolled over from Sprint 301 into Sprint 302.

### 2026-12-29 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813575216937660
- **Summary:** ENG-91600 (Teams transcript provider in authn-proxy) rolled over into Sprint 302 after Sprints 299–301.

### 2026-12-29 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882813552846277787
- **Summary:** ENG-91601 (call the Teams provider from meetings-api) rolled over into Sprint 302 after Sprints 299–301.

### 2026-12-29 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882981233480618986
- **Summary:** ENG-86326 (extract developmental signals from meeting transcripts) rolled over into Sprint 302; previously in Sprints 296 and 299–301.

### 2026-12-29 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880791610923687514
- **Summary:** ENG-89633 (reconcile meetings with available transcripts for edge cases) rolled over into Sprint 302 after Sprints 298–301.

### 2026-12-30 — gmail
- **Who:** Nithya Rajan (Zoom)
- **Where:** https://mail.google.com/mail/#all/thread-f:1884805525943220978
- **Summary:** Zoom prod app approval: on 29 Dec, Nithya asked Anuj to add the justification under the reported vulnerability and resubmit the application for security review; no reply in the thread yet.

### 2026-12-30 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798603212031209
- **Summary:** MS Teams transcripts: ENG-92022 still in Code Review (haven #7708, meetings-api #498 open); ENG-92067 In QA (5wd); ENG-92068/92050/92070 (9wd) and ENG-92066 Ready for QA; ENG-92088 and ENG-91836 On Hold.

### 2026-12-31 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798689642631119
- **Summary:** MS Teams transcripts: ENG-92022 still in Code Review (8wd; haven #7708 and meetings-api #498 open); ENG-92067 In QA (6wd); ENG-92066/92068/92070/92050 Ready for QA (10wd); ENG-92088 and ENG-91836 On Hold.

### 2027-01-01 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798776020333309
- **Summary:** MS Teams transcripts: ENG-92022 still in Code Review (9wd; haven #7708 and meetings-api #498 open); ENG-92067 In QA (7wd); ENG-92066/92068/92070/92050 Ready for QA (11wd); ENG-92088 and ENG-91836 On Hold.

### 2027-01-01 — gmail
- **Who:** Hiten Khuman (via Jira weekly update)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1886144443625531707
- **Summary:** Digest surfaces an older ENG-92088 comment (about 8 days old): as confirmed on that day's scrum call, no transcript-delay items will be shown to end users and "everything will remain as it is" (preview is truncated).
