# AI-203 / ENG-80931 — AI-Powered Skill-to-Learning Matching Engine

**Aha:** `AI-203` (Tier E in Aha custom field, but scored highest: 10/8/10/10) · **Jira:** ENG-80931 (Draft, **unassigned**, 0 sprint pull)
**Owner:** Nellie (Aha) / **unassigned in Jira** ← largest delivery risk
**Composite score:** 34 (highest)
**Bucket:** P0

## Signals

> **2026-06-30 backfill** — entries below (2026-06-16 → 06-29) from Zoom AI-summaries of the Rec.-Architecture / PDP / Learning-Recommendations sessions. ("Learning Recommendations" 6/16, UUID 8DB0EFDD, had NO recorded assets.) These share the inference substrate + integration platform with [[ai-201-meeting-transcripts]].

### 2026-06-29 — Substrate + skill-graph strategy locked (direct LM inference server, Gemma 4 by Aug 10, 64K ctx; mentor matching SQL-first→graph)
**Source:** Zoom — "Rec. Architecture Sync-up" 2026-06-29 (UUID CDD007A8-BB42-489F-8DC7-021FD16F8CF9). AI summary digested.
**Type:** architecture
**Owner-impact:** Nellie, Sagar, Pankaj, Aryan, Nitish, Lalit

MVP inference path = **direct LM inference server endpoint** (LM Proxy bypassed — structured/function calling via LangChain not yet prod-ready), **Gemma 4 in production by ~Aug 10**, **64K context** default. Hybrid recommendation strategy: pre-generate per-(skill × proficiency) learning-path steps offline (LLM self-eval + human review before deploy), personalize/re-rank at runtime with user context. **Mentor matching: deterministic SQL first** (peers at ≥ proficiency), **skill graph with semantic embeddings later** for adjacency/career-path inference. End-to-end latency target ~5–10s worst case (Nitish to measure Gemma 4 + API). Only the user's selected LMS platform is queried at runtime. **Lalit owes spike stories** per component (skill graph, pre-processing, runtime generation).

**Implication for ranking:** Substrate de-risked; shares the exact stack decision with AI-201 (transcripts OPEN-D11). Aug 10 Gemma-4 prod date is the hard gate.

### 2026-06-23 — LLM-fallback recommendations always-on; ~10s LMS latency acknowledged; goal-conversion deferred
**Source:** Zoom — "PDP: AI Recommendation sync" 2026-06-23 (UUID C80A0846-7405-45DA-9369-528F730AC0B8). AI summary digested.
**Type:** scope-decision + architecture
**Owner-impact:** Nellie, Nataliya Kolb, Nataliia Savenko, AI team, Lalit

LLM-generated recommendations shown **always** — as default when LMS is off, and as a loading fallback while LMS fetches (~**10s** real-time latency); both render in the same UI location and are per-org configurable. **Summer MVP = happy path** (course selection + AI recommendation placeholder); converting AI recommendations into PDP/development goals **deferred** (open design hole — how to persist rec text into a goal without loss). Nellie proposed an internal **Talent API** endpoint queryable by the LLM for colleague skill proficiency (mentor recommendations); AI guardrails/anti-hallucination prompt work owned by AI team.

**Implication for ranking:** Expands the AI surface for summer (fallback always-on) while deferring goal-conversion to V2.

### 2026-06-22 — Unified /LMS endpoint live in sandbox; two-phase LLM (search-terms → re-rank); latency unmeasured
**Source:** Zoom — "Rec. Architecture Sync-up" 2026-06-22 (UUID 7AA19AFC-D66A-436C-9D28-FEA559D31DAE). AI summary digested.
**Type:** architecture + open-question
**Owner-impact:** Nitish, Rinku, AI team, Lalit

New `/LMS` endpoint (LinkedIn, Udemy, Docebo) returns standardized course data filterable by keyword + difficulty; LMS call latency ~ms but the **two-phase LLM overhead (generate search terms → re-rank) is unmeasured → dedicated latency spike required.** AI search terms use profile context, not just raw skill names. Docebo is org-internal-only (structurally weaker for broad discovery). Nitish to test `/LMS` against real customer tokens (via Rinku); sandbox catalog breadth may not be representative.

**Implication for ranking:** Integration plumbing exists; latency of the LLM-augmented flow is the open scalability question.

### 2026-06-19 — Transcripts = first validation use case for the new event-based integration platform; LMS = tech debt to migrate
**Source:** Zoom — "PDP - Integrations LMS work discussion" 2026-06-19 (UUID EAF87C52-0810-44CC-8448-E36D6B560867). AI summary digested. (Cross-posted to [[ai-201-meeting-transcripts]].)
**Type:** architecture + cross-team
**Owner-impact:** Pankaj, Nitish, Jason Sites, Danish, Okan, Lalit

Decoupled event-based integration platform is the strategic direction; existing LMS integrations become tech debt to migrate **after the new architecture is validated on meeting transcripts first**. Semantic-embedding (skills/competency) search agreed over text-based LMS search. **EOJ-2026 technical freeze** on contracts/protocols to protect August. Cross-functional team (Pankaj/Nitish/Emerson/AI/SDET/Okan/Danish); Monday 9:30 technical review (Jason Sites).

**Implication for ranking:** PDP/LMS recs now share webhook + AI-platform infra with AI-201 — coordination + Danish bandwidth are shared risks.

### 2026-06-16/23/29 — Nellie steering: PDP prototype is now a deliverable; 10/20/70 learning-plan framework; Talent API dependency; Custom Roles on hold pending Alex
**Source:** Zoom — "Lalit / Nellie 1:1" 2026-06-23 (UUID 2FE3D86A) + 2026-06-29 (UUID 25E15DB1) + "AI Projects Debrief" 2026-06-16 (UUID DB2BD344). AI summaries digested.
**Type:** stakeholder-position + scope
**Owner-impact:** Lalit, Nellie, Natalia (designer), Jason Seitz (Talent), JZ

Nellie elevated the **AI-recommendation prototype from exploratory to an expected deliverable** (goal-based learning suggestions + find-similar-skill users), gated on designs from **Natalia** (on leave — design-direction + token-usage discussion with Natalia + JZ deferred to her return). Confirmed **learning-plan framework: 10% study / 20% social / 70% practical projects** (courses → social → capstone w/ assessments). New cross-team dependency: a **privacy-preserving Talent-team skill-search API** (Lalit → Jason Seitz). Learning recommendations named the **next product track after transcripts**. PDP / Custom-Roles platform work **on hold pending Alex's return**.

**Implication for ranking:** AI-203 actively progressing under Nellie; key risks = Natalia's availability + the new Talent API dependency.

### 2026-05-13 — Scope decision: AI-generated guidance IS in v1 (Lalit)
**Source:** Lalit session 2026-05-13
**Type:** scope-decision (locked, pending refinement call confirmation)
**Owner-impact:** Lalit, Nellie, AI team, Sales (Nataliya)

V1 includes both LMS-content matching AND AI-generated guidance when LMS gaps exist. Aligns with Sales narrative already in market (Nataliya, Sony Interactive opp). Aha description needs widening to match.

**Implication for ranking:** Effort goes up (call it 5 vs original 4) → composite drops from 34 to 33 but still #1. Risk of unowned/unstaffed epic is now sharper.

### 2026-04-23 — Customer-facing framing has shifted: AI generates content when LMS gaps exist
**Source:** [Slack #oppty_sony_interactive](https://betterworks.slack.com/archives/) — Nataliya Kolb
**Type:** scope-decision (expanding)
**Owner-impact:** Product, Sales, AI team

> "We're still delivering AI-powered development plans and adaptive learning, just not framing them as traditional skills-gap analyses. Employees can get personalized upskilling guidance based on the skills they want to develop via LMS integrations, and if content isn't available, AI will generate practical guidance and next steps."

The Aha description is narrower (match employee skill gaps to LMS content). Sales is now positioning AI-generated guidance as a fallback when LMS doesn't have content. **Scope expansion via Sales narrative — not yet reflected in Aha or Jira.**

**Implication for ranking:** Already at P0; this expands effort. Need a scope-lock conversation before refinement.

### 2026-05-13 — No Jira assignee, no sprint pull, despite highest composite score
**Source:** Jira query (this session)
**Type:** risk
**Owner-impact:** Nellie, Lalit (during walkthrough)

ENG-80931 is unassigned and has zero open-sprint items. For the highest-scored Aha feature in the release, this is the gating delivery risk.

**Implication for ranking:** Either reaffirm P0 and resource it, or downgrade. Walking through Nellie.

### 2026-06-16 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ecfaff3f721aa5 — "Meeting assets for Learning Recommendations are ready!"
- **Summary:** Zoom summary arrived for a "Learning Recommendations" meeting today; AI could not generate a summary due to insufficient transcript — signals the topic is being actively discussed in calls.

### 2026-06-19 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ede613388803a2 — "Meeting Summary for PDP - Integrations LMS work discussion"
- **Summary:** Cross-functional sync (Sriram, Nitish, Jason Zhang, Pankaj, Rinku, Lalit) on LMS integration architecture for AI course recommendations: Jason flagged accuracy limitations of text-based search and proposed semantic embedding on skills/competencies; Nitish to deliver unified LMS endpoints (Udemy, LinkedIn, Docebo) in ~2 weeks; cross-functional team (AI + Integrations + Goals + SDET) formed; all technical decisions to freeze by end of June to protect August delivery timeline.

### 2026-06-22 — slack
- **Who:** Lalit Maharana (morning brief)
- **Where:** [Self-DM morning brief](https://betterworks.slack.com/archives/D0B0W25MMV2/p1782095691045329)
- **Summary:** "Rec. Architecture Sync-up" with Jason Zhang (10:00–10:45 PM IST tonight) appears on calendar but conflicts with Lalit/Nellie 1:1 (10:00–11:00 PM); one must be rescheduled — flags a scheduling risk against the end-of-June architecture-freeze deadline established in the Jun 19 LMS sync.

### 2026-06-23 — gmail
- **Who:** Nataliia Savenko (nataliia.savenko@betterworks.com)
- **Where:** Email thread 19ef2f708dabfd0c — "Invitation: PDP: AI Recommendation sync @ Tue Jun 23, 2026 8pm – 8:30pm (IST)"
- **Summary:** Calendar invite to Lalit, Nellie, and Nataliya Kolb for a 30-min AI Recommendation sync; stated purpose is to align on UI visuals and requirements for the scenario where a user has no LMS configured or no relevant courses are available — directly addresses the AI-generated guidance fallback path in AI-203 scope.

### 2026-06-23 — gmail
- **Who:** Nellie LeMonier (nellie.lemonier@betterworks.com via Google Drive)
- **Where:** Email thread 19ef27a7fed85ab6 — "Document shared with you: AI_Usage_Ratings_Report"
- **Summary:** Nellie shared a Google Doc "AI_Usage_Ratings_Report" with Lalit (CC: Jason Zhang, Tejas S); based on Tejas' data pull, Nellie conducted further analysis on AI usage ratings — likely a quality baseline or release readiness input for the recommendations engine.

### 2026-06-23 — gmail
- **Who:** Jason Zhang (jzhang@betterworks.com)
- **Where:** Email thread 19ef051172abdcdc — "Updated invitation: Rec. Architecture Sync-up @ Weekly from 10pm to 10:45pm on Monday (IST)"
- **Summary:** Jason Zhang updated the Rec. Architecture Sync-up to a weekly recurring Monday slot (10–10:45pm IST) — confirms the architecture sync for the recommendations engine is now a standing weekly cadence, resolving the one-time scheduling conflict flagged in the Jun 22 morning brief.

### 2026-06-24 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ef592c2dbdfe94 — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Lalit/Nellie 1:1 (Jun 23): Discussed AI recommendation endpoint design for learning plans based on pre-fed user skills/goals context; Nellie flagged need for a new talent-team API to find users with similar skills (Jason Seitz to contact); Lalit proposed 70-20-10 holistic learning model (courses → social → capstone); action items: Lalit to fine-tune AI rec prototype and share with Nellie, and reach out to Jason Seitz on skills API privacy requirements.

### 2026-06-25 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19efe0b21f3eb13c — "Meeting assets for Pankaj <> Lalit Weekly Sync are ready!"
- **Summary:** Zoom summary for Pankaj <> Lalit weekly sync: discussed LMS course catalog architecture (per-customer vs. centralized, with latency/licensing tradeoffs), AI skills matching and assessment provider integration (Darwin Box, Lightcast), skill proficiency validation flow for managers, and self-service prompt management for AI-generated summaries; Pankaj to finalize course catalog approach; Lalit to share Agentic Framework case studies and work on standardizing business entities and custom role permissions.

### 2026-06-29 — slack
- **Who:** Nataliia Savenko / Nitish Devadiga
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1782732412563249)
- **Summary:** Nataliia shared the full end-to-end flow doc (Confluence) for the recommendations feature, requesting Pankaj review "technical confirmation needed" sections; Nitish confirmed AI+LMS integration side looks good but raised 3 open questions about the downstream goal-creation flow — (1) whether "Save PDP for skill" means goal-skill linking, (2) whether draft goal creation should use a modal rather than a background process, and (3) which goal structure to use when creating goals from selected courses (parent+milestone-per-course vs. parent with all courses). Nataliia confirmed all questions escalated to the goals team in a relevant spike.

### 2026-07-02 — slack
- **Who:** Nitish Devadiga
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1782978755663329)
- **Summary:** Shared Colab notebook implementing the two-phase LLM course recommendation pipeline (query generation + re-ranking) using unified LMS endpoints (LinkedIn + Udemy on rainforest); tested with Betterworks Gemma (~17 tok/s) and OpenAI GPT-5-nano (50–130 tok/s variable) — results available for team comparison and refinement.

### 2026-07-02 — slack
- **Who:** Nitish Devadiga
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1782979206171559)
- **Summary:** Posted benchmark results: GPT-5-nano with minimal reasoning = ~6s latency but hallucinates on re-ranking; GPT-5-nano with low reasoning for re-rank only = 13–15s, no hallucination; Gemma 4 = ~30–40s; re-ranking provides noticeable quality uplift; deterministic interleaved overlap with LLM re-rank is <50% — confirms re-ranking is worthwhile.

### 2026-07-02 — gmail
- **Who:** Nataliia Savenko (nataliia.savenko@betterworks.com)
- **Where:** Email thread 19f22de88a9a7f1f — "Invitation: PDP: AI Recommendation Performance and Latency @ Mon Jul 6, 2026 7:30pm–8pm (IST)"
- **Summary:** Nataliia scheduled a cross-functional sync (Nellie, Pankaj, Lalit, Rinku, Nataliya Kolb, Anastasiia Voronina, Nitish) for Mon Jul 6 to review Nitish's LLM spike results and decide on the latency strategy and Summer PDP scope — architecture decision gate now formally calendared.

### 2026-07-02 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f220d476d2e4c5 — "Meeting assets for Pankaj <> Lalit Weekly Sync are ready!"
- **Summary:** Pankaj/Lalit weekly sync: Lalit presented holistic 70-20-10 skill development plan for PDP (formal LMS courses, social/influencer discovery, experiential learning, mentor matching); Pankaj raised liability concerns about recommending specific influencers and questioned value vs. user self-directed search; agreed to tone down social recs, focus on search-term provision and user-led tracking; Pankaj to review with Nitish and potentially schedule a separate call.

### 2026-07-03 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com) — Nellie / Lalit meeting
- **Where:** Email thread 19f23c84c313ab4d — "Meeting assets for Nellie / Lalit are ready!"
- **Summary:** Nellie/Lalit PDP scoping session (Jul 2): V1 scope narrowed to courses + mentor connections only (internal content, no public internet sources); customizable judge prompt for enterprise content guardrails; thumbs up/thumbs down feedback mechanism on AI recommendations. Action items: Lalit to validate recs with CS, start Slack thread with Nellie/Chao/Jay-Z on mentor matching architecture, explore AI-generated recs for leadership/strategy goal types, discuss Connect-with-Mentor feature ownership with JV and Nitesh.

### 2026-07-06 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f3886584065824 — "Meeting assets for Integrations/AI Cross Team Sync are ready!"
- **Summary:** First weekly alignment call for summer projects between the integrations and AI teams; AI-203 shares integration platform infrastructure with AI-201 — this standing sync covers both tracks.

### 2026-07-07 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f3bd87a162d445 — "Meeting assets for Course recommendations are ready!"
- **Summary:** Meeting focused on designing a two-phase AI-powered course recommendation system for an LMS integration; action items and full summary now available in Zoom.

### 2026-07-06 — PDP: AI Recommendation Performance and Latency (zoom)
**Source:** Zoom — "PDP: AI Recommendation Performance and Latency" 2026-07-06 (UUID 9ECD0C03-1234-465A-9883-216AE7462CDA)
**Type:** scope-decision
**Owner-impact:** Nitish, Nellie, Nataliya Kolb, Nataliia Savenko, Pankaj, Rinku, Lalit

Nitish's latency investigation confirmed the two-pass course-recommender (query generation + re-ranking) runs 30–40s end-to-end on Gemma 4, dominated by the ~30s re-ranking pass; GPT-5 Nano hits ~15s but is ruled out for production (not private, variable cost). The team decided to fire the upskilling-steps and course-recommendation requests in parallel on skill selection to mask latency, ship the deterministic SQL-driven mentor-connect step immediately regardless of AI readiness, and build+test the real user experience before pursuing streaming/preprocessing mitigations with the AI team. Preprocessing was judged likely wasteful given the combinatorial skill×level×user space (~1,000 skills/user).

**Implication for ranking:** Reinforces (doesn't change) the MVP-first latency approach already locked on 2026-06-29 — this session supplies the concrete numbers (30–40s, 17 tok/s Gemma 4) and rules out preprocessing as a near-term lever; streaming stays an AI-team follow-up, not a summer blocker.

### 2026-07-06 — Integrations/AI Cross Team Sync (zoom)
**Source:** Zoom — "Integrations/AI Cross Team Sync" 2026-07-06 (UUID FB70D4B2-1D82-4B9E-A8C7-F315DC57F85F)
**Type:** scope-decision
**Owner-impact:** Nellie, Lalit, Nataliya Kolb, Nitish, Jason Zhang, Sagar, Okan, Danish, Pankaj

First Integrations↔AI weekly sync confirmed the MVP plan: parallel AI requests (upskilling steps + course recommendations) on skill selection, ship without preprocessing/streaming first, treat streaming as a V2 phase requiring multi-hop infra work (API gateway, LM Engine, inference server, DevOps), and defer skill-graph to a future phase (Okan's proposal judged not feasible before August). Danish demoed a working webhook gateway MVP for Zoom (events → internal topic); LMS integration confirmed bring-your-own for clients beyond Docebo-internal.

**Implication for ranking:** Formalizes the latency approach as a cross-team commitment (not just an AI-side call) with named owners (Jason on streaming PoC, Lalit/Nitish on mock-data test scenarios); the webhook gateway MVP now existing gives AI-201 a shared dependency to track.

### 2026-07-07 — Course recommendations (zoom)
**Source:** Zoom — "Course recommendations" 2026-07-07 (UUID B183C2AC-EE91-46CE-9741-136FECDB37F2)
**Type:** scope-decision
**Owner-impact:** Nitish, Pankaj, Lalit

Nitish and Lalit confirmed the two-pass pipeline (query generation → re-rank) as the current working approach, with round-robin interleaving used to merge multi-query results into a diverse top-20 set; re-ranking was judged necessary since raw LMS provider ranking surfaces irrelevant courses (e.g., a Snowflake cert for a PM). The team agreed dislike-as-metric is insufficient (conflates latency dissatisfaction with quality) and committed to automating comparative evaluation of two-pass vs. single-pass and per-provider variations rather than deciding manually.

**Implication for ranking:** Adds a concrete automation/eval action item (golden dataset + multi-strategy harness) ahead of committing to one recommendation architecture — worth checking status of before the next PDP scoping decision.

### 2026-07-08 — gmail
- **Who:** Nitish Devadiga (via Zoom AI summary)
- **Where:** Zoom meeting "PDP Stand Up" (email to lalit.maharana@betterworks.com)
- **Summary:** Nitish presented Google Colab work on text processing — likely LLM inference/evaluation for the learning recommendations pipeline.

### 2026-07-08 — slack
- **Who:** Nitish Devadiga
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1783492209130109)
- **Summary:** Architecture rationale posted against LMS catalog sync: GraphQL migration blocks REST API auth needed for catalog, syncing 7k+ Udemy courses adds infra + periodic embedding jobs, Docebo is internal-only (not useful for real skills). Confirmed two-pass pipeline latency: ~10s query generation + ~30s re-ranking; enrollment status for Udemy deferred to phase 2. Real optimization path is iterative — inference servers, caching, smarter offline re-rank.

### 2026-07-08 — Fake-latency UX pattern adopted to mask AI delay; optimization deferred pending NVIDIA inference release; MVP-first reaffirmed (zoom)
**Source:** Zoom — "PDP Stand Up" 2026-07-08 (UUID 145B3FE9-9CE5-4E7E-AA3D-36FCBEC6205B)
**Type:** scope-decision
**Owner-impact:** Nitish, Sriram CS, Pankaj, Nataliia, Rinku, Harikrishnan

Team adopted a psychological "fake latency" loading pattern to hide the ~10s AI-recommendation delay: show predetermined "Connect with a Mentor" (~2s) and "Take Courses" (~3s) steps first, then surface AI-generated suggestions once ready. Latency optimization (MTP Raptors for Gemma, ~2x speedup; scale-graph approach) is explicitly deferred — the AI team (Jay-Z) is blocked on an upcoming NVIDIA inference-server release and won't prioritize optimization work until then. Sriram reaffirmed the MVP-first sequencing already locked 2026-06-29/07-06: build remaining features now, optimize latency closer to release. Pankaj's completed front-end screen (currently staged in Rainforest) still needs design/product review before further testing to avoid rework.

**Implication for ranking:** No change to the locked MVP-first/latency-fallback strategy, but adds a hard external dependency (NVIDIA release timing, outside Betterworks' control) as the gate on any future latency improvement — worth flagging if Aug 10 Gemma-4 prod date or the release date slips.

### 2026-07-08 — Course-recommendation summer delivery reconfirmed to Nellie; Sagar/Hemant review round committed (zoom)
**Source:** Zoom — "Nellie / Lalit" 2026-07-08 (UUID 01A86199-2B52-4C03-8F03-CBAB29BE3129)
**Type:** commitment
**Owner-impact:** Lalit, Nellie, Mitesh, Sagar, Hemant

Lalit confirmed to Nellie that the PDP/course-recommendation feature remains on track for summer delivery, with Mitesh dedicated to the work and Sagar + Hemant committing to one review round before release. Reported alongside the Zoom-transcript summer confirmation in the same 1:1 (see [[ai-201-meeting-transcripts]]).

**Implication for ranking:** Reaffirms delivery confidence already built up through the 07-06/07-07 architecture and latency-strategy decisions — no new scope or risk, but closes the loop with Nellie on summer commitment.

### 2026-07-09 — slack
- **Who:** Jason Zhang
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1783554539837789)
- **Summary:** Jason Zhang pushed hard for embeddings-based course retrieval over LLM query generation: confirmed course data (name + description) is retrievable from Udemy/Docebo; argued embeddings sidestep org-categorization unreliability and are deterministic, sub-100ms, and testable — vs. ~35s for the two LLM phases; framed the LLM's role as mapping free-text goals → skills (generative step), not retrieval (similarity step). Proposed adding an embeddings comparison cell to Nitish's spike notebook alongside LLM and interleave baselines + a Docebo sandbox check. Also flagged a hardcoded API key in the Colab notebook that needs rotation before further sharing.

### 2026-07-09 — slack
- **Who:** Rinku Ravi
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1783575316125339)
- **Summary:** Acknowledged Jason Zhang's embeddings proposal and confirmed Nitish will investigate with JZ.

### 2026-07-09 — PDP proficiency scoring standardized to 3 buckets; vector-search course-catalog deferred to post-launch (zoom)
**Source:** Zoom — "PDP Stand Up" 2026-07-09 (UUID E5DC3E0C-436B-4CBD-A2BC-4869DB98297E)
**Type:** scope-decision
**Owner-impact:** Rinku, Nitish, Sriram, Nataliia, Eden

PDP team standardized proficiency scoring to three fixed buckets (0–33 beginner, 33–66 intermediate, 66–100 advanced) for LLM generation regardless of org-level proficiency-level configuration, keeping the underlying skill score model unchanged (Betterworks 0–100 scale). Team confirmed local course-catalog + vector search (proposed by JC/Daisy to cut latency) is deferred out of v1 due to architectural cost — to be revisited as a post-launch improvement. Full India product/eng team offsite next week (Mon–Fri) means no standups; async updates will substitute.

**Implication for ranking:** vector-search deferral keeps v1 scope contained — no change to summer timeline reconfirmed 2026-07-08; PDP Springboard board (owned by Eden) still not created as of this standup, a minor process risk to watch.

### 2026-07-10 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f4befdf6e86945 — "Meeting assets for PDP Stand Up are ready!"
- **Summary:** Friday PDP standup recap available; team discussed progress on AI feature development with Jennifer (identity unclear from snippet) — India team offsite week begins Mon Jul 13 so this is the last sync before async mode.

### 2026-07-10 — Skill-graph mentor-recommendation flow scoped for AI hackathon (zoom)
**Source:** Zoom — "Hackathon : Skill graph" 2026-07-10 (UUID 9A5206F6-96F8-4D81-8479-621A6629F6E7)
**Type:** architecture
**Owner-impact:** Lalit, Neetesh Kaushik, Dasharath, Manish Tomar, Tanveer Farooq

Team scoped a hackathon build of mentor recommendations on top of an existing skill-graph/talent-graph database (skills + user-profile nodes, semantic-similarity edges) that Neetesh already has running — the same graph substrate AI-203's mentor-matching plan calls for. Demo flow: user picks a target position → required Lightcast skills extracted → skill gaps identified → mentors ranked per skill (same-level-or-senior only), with no request/approval friction — contact goes straight to a DM or a pre-filled 1:1. Scope is hard-coded to 2–3 demo roles; the hardest open piece is mapping free-text JD descriptions to Lightcast skill IDs via LLM.

**Implication for ranking:** Prototype validates AI-203's "skill graph with semantic embeddings" mentor-matching approach earlier than planned — worth flagging to Nellie as a possible head start on that workstream if the hackathon output is reusable.

### 2026-07-10 — PDP standup: LLM struggles on proficiency differentiation in query generation; re-ranking with LMS course data works better (zoom)
**Source:** Zoom — "PDP Stand Up" 2026-07-10 (UUID 712DE033-C74B-4BC5-B6CB-0BC77DB56C73)
**Type:** risk
**Owner-impact:** Nitish Devadiga, Nataliia Savenko, Pankaj Lohmor

Nitish's updated notebooks show the LLM doesn't reliably differentiate between proficiency levels during query generation (it defaults to base world-knowledge associations, e.g. suggesting advanced React content regardless of learner level), but accuracy improves once results are re-ranked against external LMS (LinkedIn) course data. Team also decided to keep the current skeleton/shimmer loading UI as implemented and add PDP-type goal filters plus edit forms to the goals table; the regular standup converts to a refinement session next week once Pankaj is back from leave.

**Implication for ranking:** Confirms AI-203's hybrid strategy (LLM generation + re-ranking) is the right call — query-generation alone under-performs on proficiency targeting. No new risk to the Aug 10 Gemma-4 date, but query-generation quality may warrant a second look post-launch.

### 2026-07-13 — slack
- **Who:** Lalit Maharana
- **Where:** [DM (self)](https://betterworks.slack.com/archives/D0B0W25MMV2/p1783912048564419)
- **Summary:** Week-of-Jul-13 focus plan allocates T2 (adaptive learning / skill matching) blocks: write spike stories per component (skill graph, pre-processing, runtime generation) (Tue Jul 14), contact Jason Seitz (Talent) re privacy-preserving skill-search API and validate public-content sourcing with CS (Wed Jul 15), and start Slack thread with Nellie/Chao/JV on mentor matching + escalate unassigned mentor-ranking dev owner (Fri Jul 17).

### 2026-07-14 — gmail
- **Who:** Lalit Maharana, Neetesh, Manish, Abhishek, Ayush (via Zoom AI summary)
- **Where:** Zoom meeting assets email → lalit.maharana@betterworks.com (thread 19f5f759db597b6a)
- **Summary:** Talent Graph sync — Neetesh demoed Neo4j + OpenAI-embeddings skill graph (admin-side visualization, profile similarity search, mentor recommendation cards); team aligned on table view over graph view, toggle for user/skill search, exact-match prioritized over similar-match; Lalit action items: update Talent Graph design file and generate synthetic test data; Neetesh: set up local Neo4j env, implement JD→skill extraction for empty positions, add mentor recommendation logic and visual match-score indicators.

### 2026-07-14 — slack
- **Who:** Lalit Maharana
- **Where:** [#temp-hackathon-team](https://betterworks.slack.com/archives/C0BEGEBB7C4/p1784012701159859)
- **Summary:** Lalit posted detailed hackathon implementation spec for Talent Graph — admin org-skill network (skill detail side-panel, ranked similar skills), search talent graph (skill/user toggle, ranked exact+similar matches in table view, succession cards for filled and empty positions), and user-side mentor cards on talent profiles (top-3 similar-skill mentors, Slack/Teams DM action spike); FE scope: table, search, 2× card sets; team (Lalit, Manish, Abhishek, Ayush) to divide implementation.

### 2026-07-13 — LMS default-provider decision blocked on API capacity matrix; Lalit to drive Docebo vs Udemy comparison, due July 24 (zoom)
**Source:** Zoom — "LMS Integrations Sync: Default Provider for AI Recommendations" 2026-07-13 (UUID 4CD8C203-E419-45B7-8E95-8A4F1557D2A9)
**Type:** open-question + commitment
**Owner-impact:** Lalit, Jason Zhang, Nataliya Kolb, Nataliia Savenko, Nellie, Rinku (to be looped in)

Team revisited the default-LMS-provider call for AI course recommendations — original assumption was Docebo, but neither Docebo nor Udemy cleanly supports pulling individual courses/catalogs via API per Jason Zhang's and Nitish's research, undercutting the embedding-based semantic-search design that assumes full catalog ingestion. Agreed to first build an API-capability matrix (course pull, category pull, internal-vs-external metadata) comparing Docebo and Udemy before committing to a default provider. Lalit was named to drive the matrix with the India AI team, with Rinku to be looped in given the cross-team (Integrations) surface area. Nataliya set a deadline of **July 24** for alignment on provider + capabilities, citing ~1.5 months to GA. Also surfaced as a possible differentiator: exposing an org's own private Docebo courses (e.g. internal leadership programs) through personalized development plans, not just marketplace content (Udemy).

**Implication for ranking:** Adds an unplanned pre-work item (API capacity matrix) directly gating AI-203's LMS integration path, on top of the 2026-06-22 "Unified /LMS endpoint" and 2026-07-11 Docebo/Udemy architecture-rationale entries above — this is the vendor-selection layer sitting above that work. July 24 alignment deadline should be tracked against the Aug 10 Gemma-4 prod gate. Confirm with Nellie/Rinku whether the matrix warrants its own Jira spike.

### 2026-07-14 — Talent Graph: JD-coverage gap (90-95% of profiles have no linked JD) blocks auto skill-assignment; weighted exact-vs-similar ranking and mentor cards confirmed (zoom)
**Source:** Zoom — "Zoom Meeting" 2026-07-14 (UUID A498472D-2CC7-4795-96E2-3AB4D2868410)
**Type:** architecture
**Owner-impact:** Lalit, Neetesh Kaushik, Manish Tomar, Abhishek Punj, Ayush Singh

Supplements the 2026-07-14 gmail entry above (same meeting) with detail from the full Zoom transcript/summary. Key addition: Neetesh and Lalit confirmed **90-95% of talent profiles have no job description attached**, which blocks automatic skill-extraction/assignment for those profiles — no fix decided, flagged as an open gap rather than solved. On ranking logic, the team confirmed a weighted scoring system distinguishing exact skill matches from embedding-similarity matches (exact prioritized, similarity score surfaced visually), and agreed the admin/search view should support natural-language search and clearer visualization of similarity scores as future improvements (not committed for now). Confirms and extends the already-logged decisions: table view over graph view, user/skill search toggle, mentor-recommendation cards on talent profiles, and per-row action buttons ("View Talent Profile," "Add as Successor").

**Implication for ranking:** The JD-coverage gap (90-95%) is a new, previously-unlogged dependency risk for AI-203's PDP/skill-matching scope — worth flagging to Nellie since it affects how much of the profile base can get automatic skill assignment vs. requiring manual JD entry. No change to the Aug 10 gate.

### 2026-07-14 — Hackathon guidance - skill graph (zoom)
**Source:** Zoom — "Hackathon guidance - skill graph" 2026-07-14 (UUID E40BE32D-F1F8-4B6B-8F54-D62D3B1D0D3F)
**Type:** architecture
**Owner-impact:** Lalit, Neetesh Kaushik, Jason Zhang

Supplements the 2026-07-15 gmail entry below (same meeting) with full transcript/summary detail. Jason Zhang reviewed the Neo4j skill-graph demo and endorsed it for PDP recommendations, and revealed the data warehouse already has ~32K Lightcast SKU embeddings the team can reuse rather than generating their own. He proposed extending the same graph substrate into a broader "people graph" spanning goals, feedback, conversations, org-chart, and policy-engine data — beyond the current skill-matching scope — and offered to share prior internal research on that concept. Two open production concerns were flagged but not resolved: multi-taxonomy support (Lightcast vs. TechWolf skill vocabularies coexisting) and GraphDB performance/schema design at the scale of thousands of orgs with up to ~100K users each.

**Implication for ranking:** Raises AI-203 from a hackathon PoC to a potential shared-platform capability (people graph) — worth flagging to Nellie and Jason Zhang's team before MVP scoping locks in, since it could reshape the graph's data model. Multi-taxonomy and at-scale performance are new open risks to track ahead of the Aug 10 Gemma-4 gate.

### 2026-07-15 — UI scope locked: fixed filters, CSV export, Slack DM for mentor contact (zoom)
**Source:** Zoom — "Zoom Meeting" 2026-07-15 (UUID 911AF59A-0973-497B-9582-3AB53FEA38BB)
**Type:** scope-decision
**Owner-impact:** Lalit, Manish Tomar, Abhishek Punj, Ayush Singh

Team locked the admin/search UI surface for the hackathon build: fixed filters (skill, department, location, match-score threshold), CSV/table export of results, and the Explore Graph view retained alongside the table view. Mentor contact from talent profiles will go out as a Slack DM rather than any new messaging surface. The Claude-Design-generated HTML mockup was confirmed as the basis for implementation. Natural-language search and improved score-visualization (flagged as future work in the 07-14 Talent Graph entry above) were explicitly deferred, not built.

**Implication for ranking:** Narrows the AI-203 MVP surface to a concrete, buildable feature set — useful as a scope anchor for the PRD. NL search and score-visualization stay parked as later-phase items, consistent with the 07-14 entry above.

### 2026-07-15 — Demo data population: manual/scripted seeding, no random assignment (zoom)
**Source:** Zoom — "Zoom Meeting" 2026-07-15 (UUID 385CD5A3-396A-40BD-9E55-279641FA42BF)
**Type:** commitment
**Owner-impact:** Dasharath, Lalit, Neetesh Kaushik

Team agreed on a plan to populate demo data: stand up Postgres + Neo4j locally, then run a Python script that bypasses the Talent API and writes directly to the DB (using an OpenAI key) to assign role-relevant skills to profiles. Dasharath and Lalit will prepare the script/inputs; Neetesh will run it. The team explicitly rejected random or blanket skill assignment as not credible for a demo. Incumbent/position-level skill assignment was deferred until after the core skills population is done.

**Implication for ranking:** Low direct ranking impact, but confirms the demo depends on manual/local data seeding rather than any production pipeline — a gap to flag if AI-203 progresses past the hackathon stage into a real rollout plan.

### 2026-07-15 — Demo recording scope: reuse existing search API, hard-code position skills, defer LLM JD extraction (zoom)
**Source:** Zoom — "Demo Recording - Skill graph" 2026-07-15 (UUID 24240C75-C131-437F-9F9E-2D159EB63F16)
**Type:** scope-decision
**Owner-impact:** Lalit, Neetesh Kaushik, Manish Tomar

Planning call ahead of the recorded demo. Succession and mentor recommendations will reuse the existing search-by-skill API rather than a new endpoint. Position-related skills will be hard-coded for the demo rather than LLM-extracted from job descriptions — the LLM extraction engine was judged too complex to stand up in time and is deferred. Score-legend convention was fixed: green for exact match, another color for similar match.

**Implication for ranking:** Clearest AI-203 scope-narrowing signal from this batch — "hard-code position skills, defer LLM JD extraction" should be called out as an explicit MVP constraint before refinement, since it's the same JD-extraction gap flagged as unresolved in the 07-14 Talent Graph entry above (90-95% of profiles lack a linked JD).

### 2026-07-15 — Demo Recording - Skill graph: final recording — architecture, provider strategy, and differentiation case confirmed (zoom)
**Source:** Zoom — "Demo Recording - Skill graph" 2026-07-15 (UUID 20D72671-CF99-4F84-A322-98E244EB1E9E)
**Type:** architecture
**Owner-impact:** Lalit, Neetesh Kaushik, Nellie (for PRD/backlog framing)

The final recorded demo confirmed the graph architecture (skill nodes + talent-profile nodes linked by semantic-similarity edges), with Lightcast as the current skill-taxonomy provider under a plug-and-play design meant to support additional providers (e.g. TechWolf) later. Four working features were demonstrated: search-by-skill/person, succession recommendations, mentor recommendations, and CSV export. The business case cited: 68% of skills are expected to change by 2030 and 58% of the workforce will need new skills, with Betterworks' differentiator being its existing performance data versus point competitors (Workday, 8fold, Gloat, Lattice, 15Five). Proposed (not committed) next steps: a unified "work graph" spanning goals/feedback/conversations, a shared API endpoint, natural-language/voice input, mobile support, and compliance/security work needed at scale.

**Implication for ranking:** Strongest single artifact from this batch for AI-203 — the architecture and competitive-differentiation story should feed directly into PRD framing and backlog-rank scoring. The unified work-graph extension (echoing Jason Zhang's "people graph" proposal in the 07-14 entry above) is a future refinement-call scope question, not yet decided.

### 2026-07-15 — Notebook location settled; open question on skill-ID requirement for succession queries (zoom)
**Source:** Zoom — "Zoom Meeting" 2026-07-15 (UUID EABA166E-F950-46A2-8234-3124AB9EE315)
**Type:** open-question
**Owner-impact:** Neetesh Kaushik, Lalit

Team decided the analysis notebook will live inside the existing Talent API repo rather than a new standalone repo. One technical question was left open: whether skill IDs are required for succession-page position queries, or whether the existing schema can serve them without that field — Neetesh to verify.

**Implication for ranking:** Minor housekeeping decision plus one small unresolved technical question; no ranking impact, but the skill-ID question should be closed out before the succession feature is considered demo-complete.

### 2026-07-15 — gmail
- **Who:** Neetesh Kaushik, Lalit Maharana, Jason Zhang (via Zoom AI summary)
- **Where:** Email thread 19f613256e6aab1d — "Meeting assets for Hackathon guidance - skill graph are ready!"
- **Summary:** Hackathon demo to Jason Zhang: Neetesh and Lalit presented Neo4j-based skills graph (skill + talent-profile nodes, semantic embeddings, vector-indexed Cypher queries for profile similarity and mentor matching). Jason confirmed value for PDP recommendations, revealed existing Lightcast embeddings already in the data warehouse (action: Jason to Slack Lalit details), and discussed using GraphDB for broader use cases (people graph, org chart, goals, conversations). Action items: Jason to share prior "people graph" research with team; Neetesh to share demo notebook, address multi-taxonomy support and performance/scalability questions. Event-driven graph refresh via EDA flagged as future improvement.

### 2026-07-16 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f65d9a2a0ccc21 — "Meeting assets for Demo Recording - Skill graph are ready!"
- **Summary:** Zoom delivered recording assets (11:39 min) for a skill graph demo session; AI summary describes the session as focused on demonstrating talent search and succession planning functionality using the skill graph; recording available for review.

### 2026-07-15 — AI Accelerator hackathon judged: Skill Graph placed among top performers, org-wide production evaluation now planned (zoom)
**Source:** Zoom — "AI Accelerator Program: India Team Hackathon" 2026-07-15 (UUID 64C83971-E4C8-43E9-8936-D309E1669136)
**Type:** commitment
**Owner-impact:** Lalit, Neetesh Kaushik, Sriram CS, Nataliya Kolb, Maher Hanafi, Nellie LeMonier

Ten teams presented at the India Team Hackathon finale; Lalit's Skill Graph-based Recommendations entry (built by the same team as the 07-15 demo recordings above) was called out by judges as one of the strong performers, behind winner Better Ask Cal (4.51) and runner-up Internal Mobility Matching (4.04). Sriram committed to a follow-up with Nataliya, Maher, and product/engineering leadership to evaluate and plan production paths for all 10 presented ideas, including Skill Graph. Doug is to share the full judge scoring spreadsheet with participants.

**Implication for ranking:** First org-level signal that Skill Graph may get evaluated for a real production track outside the hackathon — worth flagging to Nellie ahead of the next AI-203 refinement pass, since a production commitment here would firm up the still-provisional Tier E / composite-34 scoring.

### 2026-07-20 — slack
- **Who:** Nataliia Savenko
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2)
- **Summary:** Cross-posted architectural sync update: final architectural decision for AI-Powered Adaptive Learning is paused pending API capability validation; current ~40s latency (on-the-fly LLM queries) is blocking UX; team exploring semantic search/embeddings as a lower-latency alternative.

### 2026-07-20 — slack
- **Who:** Nataliia Savenko
- **Where:** Group DM — Jason Zhang, Rinku Ravi, Pankaj Lohmor, Nataliya Kolb, Nitish Devadiga, Nataliia Savenko, Nellie LeMonier, Lalit Maharana
- **Summary:** Moved PDP/adaptive-learning architectural discussion to the main #personalised-learning-development-feature channel for broader visibility.

### 2026-07-20 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f7f5d9b6e92f53 — "Meeting assets for PDP Stand Up are ready!"
- **Summary:** PDP standup Zoom assets delivered; AI summary notes team discussed goal creation and LMS integration progress.

### 2026-07-20 — Course-recommendation search blocker escalating to JC; skill graph re-surfaced for mentor recommendations (zoom)
**Source:** Zoom — "PDP Stand Up" 2026-07-20 (UUID 4A75B7AF-30B8-4837-8023-0871420745EF) + "Lalit / Nellie 1:1" 2026-07-20 (UUID B6EF1C50-F3E9-4118-92BC-BCCC98B81B35)
**Type:** scope-decision + risk
**Owner-impact:** Pankaj, Sriram, Nataliia, Nitish, Lalit, Nellie

PDP standup: placeholder UI, goal-retrieval-for-talent-profile, and AI text recommendations can proceed now; the one live blocker is the course-recommendation/search approach — Pankaj is validating catalog-storage numbers (local vs. old, tested against a 20k-course catalog) with Nitish, then escalating directly to JC by call (preferred over Slack) rather than waiting for Thursday's LMS sign-off meeting. Separately, PDP settings changes are pending (Goldstein proposing unifying category/scope/type into one flexible labeled attribute) — team is blocked on Anuj/Varnika's final call before proceeding with goal-creation work. Skill graph (Neetesh Kaushik's hackathon build) was re-raised for mentor recommendations, tentatively winter release if it misses summer. In the Nellie 1:1 same day, Lalit confirmed Nitish/Natalia's LMS-course-recommendation POC works but has latency concerns to resolve, and reiterated the skill-graph-for-PDP reuse plan — consistent with the still-open architecture pause flagged in the 07-20 Slack signal above (40s latency blocking UX).

**Implication for ranking:** Course-rec search approach and JC sign-off are now the critical path for the LMS piece of AI-203, ahead of Thursday's meeting; latency remains the common thread blocking both the recommendation engine and the skill-graph track.

### 2026-07-22 — slack
- **Who:** Nitish Devadiga
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1784696775593959?thread_ts=1784644864.511339&cid=C0B54QF5GR2)
- **Summary:** API capacity matrix in progress; notes that LMS providers' native elastic search + ML optimizations make plain semantic embedding performance close to direct API search — without vector re-rank, the differentiation between manual search and AI recommendations in the PDP flow is thin; re-rank is necessary to justify the AI-rec layer.

### 2026-07-22 — PDP MVP scope narrowed to bare end-to-end flow under Aug 31 deadline pressure; goal permission model locked private + manager-override (zoom)
**Source:** Zoom — "PDP Stand Up" 2026-07-22 (UUID 344FE22C-FD95-49CC-A938-CC58BE04CA6F)
**Type:** scope-decision
**Owner-impact:** Sriram, Pankaj, Nitish, Saurabh, Nataliia, Rinku, Lalit

Sriram pressed the team to stop technical discussion and spikes given ~5 weeks to the Aug 31 deadline; the team agreed to ship one basic end-to-end goal-creation workflow first, without AI course recommendations, layering those in afterward. Saurabh and Nataliia locked the permission model for PDP goals as private-visibility by default with explicit manager view/edit access granted only through specific creation flows, and reviewed UI for the goals list, card layout, and skill-details panel. Pankaj is finalizing the vector-search-vs-AI-query approach with JV that night; Nitish is wrapping API-compatibility research and connecting with the AI team on the text-recommendation LLM engine.

**Implication for ranking:** Confirms the Summer PDP MVP explicitly excludes AI course recommendations at launch (consistent with the courses/mentor-matching-only V1 scope already noted 2026-07-02) — recommendations remain a fast-follow, not part of the Aug 31 commit.

### 2026-07-23 — slack
- **Who:** Jason Zhang
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1784765346315289?thread_ts=1784644864.511339&cid=C0B54QF5GR2)
- **Summary:** Jason Zhang posted a detailed technical rebuttal defending embedding-first course retrieval over LLM query generation: argues the 46% accuracy result in Nitish's notebook was a misconfiguration (wrong embedding model or missing asymmetric task prefixes for EmbeddingGemma-300m), not a valid comparison; notes local vector DB is already at 85% vs 81% for live API, confirming embeddings match or exceed provider APIs; proposes a lightweight cross-encoder rerank (~150ms) as sufficient, not a 20–30s LLM rerank; notes provider keyword-search APIs don't expose their internal ML. Requests two verification items before the architecture decision: (1) re-run the direct-embedding branch with full aspiration text as query and verified embedding config/prefixes, (2) share the pgvector notebook to confirm what the 46% branch actually embedded.

### 2026-07-23 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f8ecbf85190846 — "Meeting assets for PDP Stand Up are ready!"
- **Summary:** PDP standup Zoom assets delivered; AI summary notes meeting focused on development of AI and non-AI solutions for search — directly relevant to the embedding vs. LLM architecture debate actively underway in the personalised-learning channel.

### 2026-07-27 — slack
- **Who:** Nitish Devadiga
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1785130625313759)
- **Summary:** Nitish argued against the hybrid embedding + rerank approach: syncing catalogs and creating embeddings adds a month+ of dev time (Integrations team ownership), increases infra costs, and gains in latency/performance are marginal — recommends deferring until post-launch customer data validates the need. CC: Pankaj.

### 2026-07-27 — slack
- **Who:** Pankaj Lohmor
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1785133633417059)
- **Summary:** Pankaj confirmed that spike results show vector DB search is less accurate than expected unless augmented with AI query rewrite; team has asked the AI team (Sagar) to review their spike notebooks and suggest improvements.

### 2026-07-27 — slack
- **Who:** Lalit Maharana
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1785152547044319)
- **Summary:** Lalit followed up asking Pankaj whether the AI team had responded yet and who from AI was reviewing the spike.

### 2026-07-27 — slack
- **Who:** Pankaj Lohmor
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1785152601809689)
- **Summary:** Pankaj confirmed Sagar is now helping review the vector embedding spike — architecture decision on embedding vs. LLM approach still open, now with Sagar's involvement.

### 2026-07-27 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19fa374c7e0958d3 — "Meeting assets for PDP Stand Up are ready!"
- **Summary:** PDP standup: Nitish working on AI agent vector embedding for text recommendations (Sagar-approved architecture, 3–5 days); Pankaj completing skill-detail page and course-selection testing (PR review by tomorrow); Saurabh implementing schema changes (ticket 84673) to differentiate PDP goals from normal goals including new table and skill-ID storage; team agreed to ship simple text recommendation as MVP while leaving AI course recommendations as an open item with unknown estimates.

### 2026-07-27 — PDP standup: text-recommendation MVP scope reconfirmed; new PDP-goal schema work (ticket 84673) surfaced (zoom)
**Source:** Zoom — "PDP Stand Up" 2026-07-27 (UUID 103D24A1-3796-49F4-9893-74EDE376613E)
**Type:** scope-decision
**Owner-impact:** Nitish, Pankaj, Saurabh, Nataliia, Rinku, Sriram, Lalit

Nitish's vector-embedding text-recommendation work has Sagar's architecture approval and is 3–5 days from done; Pankaj is finishing skill-detail-page/course-selection testing with code review expected the next day. Saurabh is implementing schema changes (ticket 84673) to differentiate PDP goals from normal goals but flagged that filter-admin-view changes are out of current scope pending new UI tickets — the team confirmed backend schema work proceeds now while UI/filter-view tickets get created separately, with Saurabh recommending they wait for design input before building the UI. The team reconfirmed MVP scope: ship the simple text-recommendation path as the must-have for the summer release; AI-based course recommendations stay an open, unestimated stretch item, with aspirational features deprioritized to protect the must-haves.

**Implication for ranking:** Reconfirms the text-rec-as-MVP / AI-course-rec-as-stretch split already tracked for AI-203; adds a new schema dependency (PDP goal differentiation, ticket 84673) not previously logged.

### 2026-07-27 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19fa47c883b9324e — "Meeting assets for LMS Integrations Sync: Default Provider for AI Recommendations are ready!"
- **Summary:** Zoom summary available for the LMS Integrations Sync on default provider for AI course recommendations; meeting focused on technical discussion of the provider selection decision (Docebo vs Udemy API capability matrix established 2026-07-13, deadline July 24).

### 2026-07-29 — slack
- **Who:** Rinku Ravi
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2/p1785323861579489)
- **Summary:** Written recap of July 27 LMS Integrations Sync posted — team agreed to LLM-based query rewrite (no Vector DB) for MVP: sub-10s latency, ~70% accuracy across Udemy/LinkedIn/Docebo; Jason and Sagar to work in parallel on embedding fixes for future phases; Nataliya to schedule Monday demo to review latency and quality; Nitish owns MVP implementation targeting summer release.

### 2026-08-07 — gmail
- **Who:** Nataliia Savenko (Jira mention via jira@betterworks.atlassian.net)
- **Where:** Email thread 19fdbca36f0d8a5c — [ENG-84203 New default for skills generation](https://betterworks.atlassian.net/browse/ENG-84203)
- **Summary:** Nataliia Savenko @-mentioned Lalit and Viktoriia Bondareva on ENG-84203 ("New default for skills generation"), asking Lalit to review Viktoriia's question — indicates an active open question on the skills-generation default behavior that needs Lalit's PM input.

### 2026-08-13 — PDP goal fields default to null pending edit flow; privacy config and feature-toggle both blocked on outside confirmation (zoom)
**Source:** Zoom — "PDP Stand Up" 2026-08-13 (UUID 8F7C50BC-1027-4BAC-BA71-E51CB7EE97A3)
**Type:** scope-decision + open-question
**Owner-impact:** Saurabh Pandey, Nataliia Savenko, Pankaj Lohmor, Harikrishnan S

Team aligned on keeping PDP goals editable with changeable ownership, and decided categories/types fields should default to null at creation and be populated later during the edit flow, rather than being required up front. Two items are blocked on confirmation from outside the standup: privacy-configuration requirements await final sign-off from Varnika and Nataliia before implementation proceeds, and the proposed feature-toggle/flag approach in the Talent API is blocked on Jason's reservations — Pankaj is setting up a separate call to resolve it. Saurabh separately owes Himanshu (Talent team) confirmation on how impersonation mode should behave for PDP goals. Team also agreed to add hyperlinks in both the goals UI and completion-notification emails directing users to update skill levels once a goal completes.

**Implication for ranking:** Two open blockers (privacy config, feature-toggle) sit ahead of implementation on this track — worth checking status alongside the existing AI-203 opens (skill-graph vs. Talent API dependency) before the next PDP scoping decision.

### 2026-08-17 — slack
- **Who:** Nellie LeMonier
- **Where:** [#personalised-learning-development-feature](https://betterworks.slack.com/archives/C0B54QF5GR2)
- **Summary:** Nellie asked Lalit and Rinku to confirm AI-203 is deferred to winter and to update Aha; Jira epic identified as ENG-78495 "Talent Profile | PDP | AI-Powered Adaptive Learning" — most items still in draft except the spike.

### 2026-08-17 — gmail
- **Who:** Zoom AI summary (Nataliia Savenko, Pankaj, Nitish, Saurabh, Rinku Ravi)
- **Where:** PDP Stand Up — Zoom meeting rMlKalYmSwKKHqCRtmYSug (Email thread 1a00f8eb540a0c22)
- **Summary:** PDP Stand Up: course recommendations moving to QA; AI text recs for goal creation not yet wired (Nitish/Pankaj gap); feature-flag approach (Talent API vs core) pending JB call; Nataliia flagged overlapping Aha tickets and offered to clarify winter vs future scope — scope-risk signal for AI-203.

### 2026-08-19 — slack
- **Who:** JIRA Nudge Bot (prod deploy — Nitish Devadiga)
- **Where:** [#eng-releasemgmt](https://betterworks.slack.com/archives/C43EBBLCV/p1787107522983129)
- **Summary:** Haven v1.3206.0 → v1.3252.0 deployed to production; includes ENG-84525 (BE: AI Engine | PDP | Text-based AI-Recommendation, phase 4 — feature flag `ENG_78495_ai_powered_adaptive_learning`).

### 2026-08-19 — slack
- **Who:** JIRA Nudge Bot (new story — Nitish Devadiga)
- **Where:** [#eng-releasemgmt](https://betterworks.slack.com/archives/C43EBBLCV/p1787107523010199)
- **Summary:** New Jira story created: ENG-86344 — FE: Talent Profile | PDP | Dynamic Text to AI Recommendations Skeleton (Nitish Devadiga, feature flag `ENG_78495_ai_powered_adaptive_learning`); dev work continuing despite AI-203 winter deferral signal from 2026-08-17.

### 2026-08-20 — slack
- **Who:** Aha! bot (via Zapier)
- **Where:** [#aha-updates](https://betterworks.slack.com/archives/C0BKR5AM9R7/p1787224466810819)
- **Summary:** EMPDVT-126 "Adaptive Learning & Upskilling (AI Recommendations > PDP)" production date slipped from 2026-08-26 → 2026-09-15 in Aha.

### 2026-08-20 — gmail
- **Who:** Pankaj Lohmor, Nitish Devadiga, Nataliya Kolb, Kate, Nellie LeMonier (Zoom AI summary → lalit.maharana@betterworks.com)
- **Where:** Email thread 1a01fe9456579a36 — "Meeting assets for Integrations/AI Cross Team Sync are ready!"
- **Summary:** Demo of AI-recommended skills and PDP development goals on Rainforest: AI course recommendation is LLM re-ranking (by user skills + job title), NOT true skill gap analysis — skill gap deferred to winter; skills redesign changing from cards to pills/chips, target visible by Sep 1 (UI tickets due Aug 27); manager view still in development; Nitish to document exactly what AI components are and aren't in summer release.

### 2026-08-21 — slack
- **Who:** Jason Zhang, Nellie LeMonier
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1787264951280959?thread_ts=1787235679.134349&cid=C04N1P7N1PT)
- **Summary:** Gemma 4 locale coverage confirmed for shared inference substrate: 31 of 33 locales covered OOTB (Malay and Khmer under broader 140+ pre-training scope, may need prompt tweaks); Nellie confirmed all 31 app-supported languages supported without English fallback — timing details next week, not for customers yet.

### 2026-08-21 — gmail
- **Who:** Nataliia Savenko, Nitish Devadiga, Pankaj Lohmor, Harikrishnan S, Saurabh Pandey, Sanchit (Zoom AI summary → lalit.maharana@betterworks.com)
- **Where:** Email thread 1a0245259b779eda — "Meeting assets for PDP Stand Up are ready!"
- **Summary:** SCHEDULE RISK — course recommendation PR (Nitish) may not be ready by Monday Aug 24; code freeze is Tuesday Aug 25; AI force recommendation and manager view both not yet in QA; Harikrishnan on leave Mon–Wed next week leaving Sanchit as sole QA; Nataliia to communicate today if completion is at risk; team to use external PDP Slack channel to expedite pending approvals.

### 2026-08-25 — slack
- **Who:** Mollie Barz
- **Where:** [#salesteam](https://betterworks.slack.com/archives/C04KBSK65/p1787597299477829)
- **Summary:** Summer '26 Release internal e-learning (Betterworks University) now live; Adaptive Learning & Upskilling listed under Talent Intelligence alongside Individual Development Plans — GTM enablement sessions 8/27 + 9/2, PMs joining to demo live.

### 2026-08-26 — slack
- **Who:** JIRA Nudge Bot (release deploy)
- **Where:** [#eng-releasemgmt](https://betterworks.slack.com/archives/C43EBBLCV/p1787712939095259)
- **Summary:** Multiple AI-powered adaptive learning PDP stories shipped: ENG-86555 (Admin PDP text updates), ENG-84527 (Display text-based AI recommendation), ENG-86641 (Create milestone from AI text recommendation) — all under ENG_78495_ai_powered_adaptive_learning branch.

### 2026-08-28 — slack
- **Who:** Aha! bot (via Zapier)
- **Where:** [#aha-updates](https://betterworks.slack.com/archives/C0BKR5AM9R7/p1787864021749779)
- **Summary:** EMPDVT-126 "Employee Profile | Adaptive Learning & Upskilling (AI Recommendations > IDP)" workflow status changed In development → Shipped in Aha — feature marked shipped as of today.

### 2026-08-28 — slack
- **Who:** BetterBrain (bot)
- **Where:** [#tmp_betterbrain_support_articles](https://betterworks.slack.com/archives/C0BC58PEQD9/p1787917042804149)
- **Summary:** AI-203 (AI-Powered Skill-to-Learning Matching Engine) flagged for support doc triage — current article matches are weak/generic (top score 0.344); human review needed to choose update-existing or generate-new-draft action.

### 2026-08-28 — slack
- **Who:** BetterBrain (bot)
- **Where:** [#tmp_betterbrain_support_articles](https://betterworks.slack.com/archives/C0BC58PEQD9/p1787917044322389)
- **Summary:** EMPDVT-126 "Employee Profile | Adaptive Learning & Upskilling (AI Recommendations > IDP)" flagged for support doc triage — shipped feature needs doc coverage; current article candidates are weak/generic matches (top score 0.33); awaiting human reply command.

### 2026-09-01 — gmail
- **Who:** Nellie LeMonier, Lalit Maharana (Zoom AI summary)
- **Where:** Email thread 1a05d6279eaa57ce — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Lalit tasked to review Natalia's skill gap analysis prototype and align on AI roadmap fit, potentially as a MCP tool in Performance Partner (AI221); PDP Phase 2 retro with Pankaj also planned.

### 2026-09-30 — slack
- **Who:** Akhil Desai
- **Where:** [#temp_accelerator_program_leads](https://betterworks.slack.com/archives/) — 2026-09-30 12:49 IST
- **Summary:** Engineering Arch and Product walkthrough scheduled for Oct 1, 9–9:45 AM IST; "Skill Graph based recommendation" is one of three topics (alongside BetterAskCal and Internal Mobility), with 15 min per team; leads tagged include Aakansha Srivastava, Pankaj Lohmor, Prasanna Poojary, Sriram CS.

### 2026-10-23 — slack
- **Who:** Lalit Maharana
- **Where:** DM Nataliia Savenko/Lalit — 2026-10-23 18:30 IST
- **Summary:** Lalit added ENG-88995 (Mixpanel events for PDP/Adaptive Learning) and asked Nataliia to review.

### 2026-10-27 — gmail
- **Who:** Sagar Bhat / Lalit Maharana (Zoom AI summary)
- **Where:** [Meeting assets for Sagar / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880188548543723814)
- **Summary:** Feedback-driven recommendation EDA: EDA test next week (pending feedback-event spec + Hemant's pipeline), LLM Engine integration ~mid/end-Nov (60–70% confidence), prod ~mid-Dec; new "draft" recommendation stage and WebSocket need raised; Lalit to review dev-goal/recommendation logic docs.

### 2026-10-27 — gmail
- **Who:** Rinku, Nitish Devadiga, Pankaj Lohmor, Sujith Kharvi, Sriram CS (Zoom AI summary)
- **Where:** [Meeting assets for PDP + Career Path Stand Up](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880121752983006831)
- **Summary:** Nitish finished skill-enrichment architecture (precursor to recommendations) for review with parent + AI teams; Pankaj started backend stories without final Jason/talent approval, frontend on Claude designs (no Figma); ~4 sprints left in quarter, KT to Danish/Yogendra before Diwali PTOs.

### 2026-10-27 — gmail
- **Who:** Nellie LeMonier (Aha digest)
- **Where:** [[AHA] Recent changes to AI](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880129575126696235)
- **Summary:** AI-238 PDP AI Services – Phase 2 re-ranked 17 → 8 and moved from AI-R-28 Winter 2026 to AI-R-29 Spring 2027.

### 2026-10-28 — gmail
- **Who:** Rinku, Nitish Devadiga, Pankaj Lohmor, Sujith Kharvi (Zoom AI summary)
- **Where:** [Meeting assets for PDP + Career Path Stand Up](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880212144040896590)
- **Summary:** Skill-enrichment architecture awaits Sagar's alignment with the Talent team (1–2 days) before finalizing; Pankaj flagged a data-storage discrepancy needing Talent input; tech-doc review in progress.

### 2026-10-28 — gmail
- **Who:** Hemant Kumar (Jira notification)
- **Where:** [ENG-88995 Mixpanel Events for PDP/Adaptive Learning](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880216871748043552)
- **Summary:** Hemant self-assigned ENG-88995 and moved it Draft → Ready for Refinement.

### 2026-10-29 — gmail
- **Who:** Rinku, Sriram CS, Nataliia Savenko, Pankaj Lohmor, Sujith Kharvi, Nitish Devadiga (Zoom AI summary)
- **Where:** [Meeting assets for PDP + Career Path Stand Up (Oct 28)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880303797540164792)
- **Summary:** Career path moved from position hierarchy to jobs. The Dec 15 winter release is at risk and may ship manual position selection without AI; AI skills-for-position is now targeted at Jan 18–23. Sriram flagged the risk of shipping a non-AI marquee feature, and Pankaj will document the cross-pod blockers for Maher.

### 2026-10-29 — gmail
- **Who:** Rinku (calendar)
- **Where:** [Canceled: PDP + Career Path Review + Demo](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880381991495551397)
- **Summary:** The Oct 29 PDP + Career Path review/demo was cancelled ("no updates for tonight").

### 2026-10-30 — gmail
- **Who:** Rinku, Sriram CS, Nataliia Savenko, Pankaj Lohmor, Nitish Devadiga, Sujith Kharvi (Zoom AI summary)
- **Where:** [Meeting assets for PDP + Career Path Stand Up](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880395240958729200)
- **Summary:** Sriram called the December AI MVP non-negotiable (Dec 15 winter release, no January option) and said the project is at risk. Rinku's plan has critical milestones on Nov 2–6 (dev planning, architecture sign-off, schema finalization). Position recommendations and match score still need product clarity. Two developers from Integrations are joining next week.

### 2026-11-11 — gmail
- **Who:** Zoom AI summary — Rinku, Nataliia Savenko, Danish Sharma, Sujith Kharvi, Pankaj Lohmor
- **Where:** [Meeting assets: PDP + Career Path Stand Up (Nov 10)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881480601557944579)
- **Summary:** Team aligned on Jason's architecture proposal. The Winter MVP uses a deterministic fit score and skips semantic matching. Sujith's Jobs PR is awaiting Jason's review.

### 2026-11-11 — gmail
- **Who:** Zoom AI summary — Rinku, Pankaj Lohmor, Jason Sites, Nataliia Savenko, Nataliya Kolb, Danish Sharma, Nellie LeMonier, Sriram CS, Donnie Ellstrom, others
- **Where:** [Meeting assets: Career Path + PDP Cross Sync Call (Nov 10)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881495394449538806)
- **Summary:** MVP scope locked: skill recommendation, deterministic match score (~60–75% threshold), AI role recommendations, and same-job-family job recommendations by rank/level. Moving from position skills to job skills, with embeddings for skill matching. Targets: demo in 1–2 weeks, ship before ~Dec 22, Dec 9 preview, Jan 12 GA. Pankaj owes a plan by Friday plus a job-recommendation architecture doc.

### 2026-11-11 — gmail
- **Who:** Hemant Kumar (Jira)
- **Where:** [ENG-88995 Mixpanel Events for PDP/Adaptive Learning](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880216871748043552)
- **Summary:** ENG-88995 moved Code Review → Ready For QA, release version v1.3728.0.

### 2026-11-16 — slack
- **Who:** Rishikesh R
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1794817779244599)
- **Summary:** embedding-api v0.0.12 is deployed to Rainforest with a new sync_skills step (ENG-90099). It pulls the latest talent skills, translates and registers new ones, and fills in Gemma and OpenAI embeddings for all 8 languages. This is the embedding substrate for skill matching.

### 2026-11-17 — slack
- **Who:** Dori Tucker / BetterBrain / Kate Malcolm
- **Where:** [#product](https://betterworks.slack.com/archives/C033TEH2T/p1794858248749539?thread_ts=1794858248.749539&cid=C033TEH2T)
- **Summary:** Dori asked whether Udemy will get AI-recommended courses in IDPs. BetterBrain (PKR-000713) and Kate confirmed that NextGen already supports Udemy Business alongside LinkedIn Learning and Docebo: up to five AI recommendations in Browse Courses, which can be added to a Development Goal. Support in Classic is unconfirmed.

### 2026-11-17 — slack
- **Who:** Rinku Ravi
- **Where:** [#pod-integrations](https://betterworks.slack.com/archives/C04011PT0NQ/p1794842556717549)
- **Summary:** The Udemy sandbox is now active and its credentials are in Keeper for Harikrishnan, so the Udemy LMS path can be tested.

### 2026-11-19 — slack
- **Who:** Harikrishnan S (group DM with Tanveer, Nitish, Hiten, Lalit)
- **Where:** Group DM — 2026-11-19 14:11 IST
- **Summary:** Harikrishnan pointed the team to the test org Github_Nextgen21June2026 (33537), which has the LinkedIn Learning LMS enabled, for testing learning recommendations.

### 2026-11-20 — slack
- **Who:** Jason Zhang (group DM with Nellie, Lalit)
- **Where:** Group DM — 2026-11-20 10:30 IST
- **Summary:** Jason asked Lalit for the app URLs of the Conversational Intelligence and IDP / Adaptive Learning features (beyond conversations, feedback and goals).

### 2026-11-20 — slack
- **Who:** Andrea Lagan / Nova Devasia
- **Where:** #general (2026-11-19 22:28 IST) · #betterworks_india (2026-11-20 09:42 IST)
- **Summary:** LinkedIn Learning is live internally, and employees can link courses to Development Goal milestones in Champagne. This gives the team a live internal dogfood of the LMS integration.

### 2026-11-26 — slack
- **Who:** Lalit Maharana
- **Where:** https://betterworks.slack.com/archives/C0B3H64PJ93/p1795664989735509
- **Summary:** Lalit gave Jason Zhang the app URLs. IDP/Adaptive Learning has no page of its own and lives on the Profile: the development goals section (`app/#/profile/me`), the Skill Development panel with "Suggested by AI" and "Create development goal for this skill", and the admin page `app/#/useradmin/talent/development`.

### 2026-11-26 — slack
- **Who:** Harikrishnan S
- **Where:** https://betterworks.slack.com/archives/C0BF3S95Y04/p1795686992596309?thread_ts=1795602017.608219&cid=C0BF3S95Y04
- **Summary:** Across 40 demo jobs, curated job skills were 91% accurate and Danish's AI-enriched skills were 69%. The AI version missed a named core skill in 38 of 40 jobs and produced 24 clearly wrong skills and 57 duplicates. The recommendation is to use curated skills for the demo catalog.

### 2026-11-30 — slack
- **Who:** Nitish Devadiga
- **Where:** https://betterworks.slack.com/archives/C0B54QF5GR2/p1796044192503999
- **Summary:** Nitish asked Jason Zhang, Sagar and Hemant to review the llm-engine PRs for AI skill enrichment: #755 (main), #772 (prompt registry DB, stacked on #755) and #773 (in-memory test DB fix). Sagar's first review round has been addressed. Note that the 11-26 benchmark recommended curated skills over AI-enriched ones for the demo catalog.

### 2026-12-01 — slack
- **Who:** Danish Sharma
- **Where:** https://betterworks.slack.com/archives/C0B54QF5GR2/p1796129792786649
- **Summary:** Danish asked Jason Sites and Donnie to review 5 stacked talent-api PRs (#791–#795) for AI job skill generation (epic ENG-89523). They pick up to 10 Lightcast skills per job with no certifications, and cover a single-job regenerate endpoint, a bulk background run and AI generation after a CSV import.

### 2026-12-01 — slack
- **Who:** Jason Sites
- **Where:** https://betterworks.slack.com/archives/C0B54QF5GR2/p1796094138610049?thread_ts=1795773545.662209&cid=C0B54QF5GR2
- **Summary:** Jason pushed back on the career-path API design. The POSTs have no request bodies, naming is inconsistent, and it isn't clear how target_job_id is modelled or who is allowed to create a path. He suggested scoping it under /talent/development-plans/:id/career-paths and auto-creating development plans.

### 2026-12-01 — gmail
- **Who:** Nellie LeMonier (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880216871748043552
- **Summary:** Nellie set ENG-88995 (Mixpanel events for PDP/Adaptive Learning) to "Include in Release Notes: Yes", marked as not feature-flagged.

### 2026-12-04 — gmail
- **Who:** Zoom AI summary (attendees: Nataliia Savenko, Pankaj Lohmor, Danish Sharma, Nitish Devadiga, Yogendra)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883564900397331958
- **Summary:** At the PDP + Career Path stand-up, the team moved testing from the perf-test environment to Rainforest. The skill-gap branches are merged and Career Path CRUD PRs are open. Nataliia finished the non-AI career-path workflow. The Talent team takes over the job-list skills UI and will reuse Danish's generate work, and Danish's schema PR is waiting on Donnie's review.

### 2026-12-09 — gmail
- **Who:** Zoom AI summary (attendees: Pankaj Lohmor, Yogendra, Sujith Kharvi, Danish Sharma, Harikrishnan S, Sriram CS, Nataliia Savenko)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884018093683121468
- **Summary:** At the 8 Dec PDP + Career Path stand-up, Sriram said the demo env is on track for the end of the week. Code freeze is Thursday morning IST, and the risks are the LLM-engine deploy to the perf-test env and no access yet to the dev Kubernetes cluster. Nitish's LLM-engine PR must merge by 9 Dec.

### 2026-12-10 — gmail
- **Who:** Zoom AI summary (PDP + Career Path Stand Up, 9 Dec; attendees: Rinku, Nataliia Savenko, Harikrishnan S, Pankaj Lohmor, Sriram CS, Nitish Devadiga, Sujith Kharvi)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884108031879805492
- **Summary:** The demo is moving from Dev1Perf to Pluto because Dev1Perf is unstable. Nitish must fix the LLM-engine deploy by 10 Dec (Tejas deployed an older build and leaves Friday). Pankaj will coordinate the LLM-engine and Talent deploys by Friday, target LNT pre-deploy Wednesday, and have everything on Pluto by early to mid next week. Sriram says the demo is on track.

### 2026-12-11 — slack
- **Who:** Harikrishnan S
- **Where:** https://betterworks.slack.com/archives/C0BF3S95Y04/p1796915798091419
- **Summary:** Harikrishnan shared a guide plus scripts and SQL for seeding Career Path demo data on dev1-perftest. The same steps work for any test environment.

### 2026-12-11 — slack
- **Who:** Pankaj Lohmor
- **Where:** https://betterworks.slack.com/archives/C0BF3S95Y04/p1796920713650189
- **Summary:** Pankaj asked for review of the career path UI bug-fix PR (haven #7573, ENG-92443). After it merged, an E2E failure alert fired in #nextgen-haven-tests.

### 2026-12-11 — slack
- **Who:** Sriram CS
- **Where:** https://betterworks.slack.com/archives/C0AKLDMRADV/p1796969524594839
- **Summary:** Sriram said Career Path pressure on Yogendra should ease after this week and moved him to help with Paul's PR reviews in #pod-mobile.

### 2026-12-11 — slack
- **Who:** Nitish Devadiga
- **Where:** https://betterworks.slack.com/archives/C04N1P7N1PT/p1796981113113129?thread_ts=1796981113.113129&cid=C04N1P7N1PT
- **Summary:** Nitish needs AI-platform approval on llm-engine #801, which adds the perftest group back to deploy/groups.yaml. Without it, the career path branch can't be released to dev1-perftest for QA.

### 2026-12-11 — gmail
- **Who:** Zoom AI summary (PDP + Career Path Stand Up, 10 Dec; attendees: Rinku, Danish, Nitish, Sujith, Nataliia, Yogendra, Pankaj, Harikrishnan, Sriram)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884199104178829898
- **Summary:** The demo was postponed until Nitish's LLM-engine deploy lands, because only non-AI parts work today. The target is a recorded Dev1Perf demo by Friday or Monday and everything on Pluto/Orchard by the end of next week. Skill-enrichment UI work happens only if time allows (its backend is ready). Harikrishnan hit goal-service issues when creating development goals for skills marked "develop".

### 2026-12-15 — slack
- **Who:** Harikrishnan S
- **Where:** https://betterworks.slack.com/archives/C0B54QF5GR2/p1797260061076009?thread_ts=1797260061.076009&cid=C0B54QF5GR2
- **Summary:** Harikrishnan shared Career Path AI demo recordings for the winter MVP (suggested roles, suggestions that update with the aspiration note, bridge roles, development summary) across tech, finance and retail personas on dev1-perftest. He asked Nataliya, Kate and Cheryl for feedback; the Pluto date is not yet confirmed.

### 2026-12-15 — slack
- **Who:** Pankaj Lohmor
- **Where:** https://betterworks.slack.com/archives/C0BF3S95Y04/p1797331244104499?thread_ts=1797331244.104499&cid=C0BF3S95Y04
- **Summary:** Pankaj asked for review of talent-api #865, which merges latest main into the career-path demo branch and adds the pre-prod deploy tag. He also announced the career-path-demo branch deploy to the internal environment (#pod-talent-management).

### 2026-12-15 — slack
- **Who:** Sriram CS
- **Where:** https://betterworks.slack.com/archives/C0BF3S95Y04/p1797326731080219?thread_ts=1797318235.830129&cid=C0BF3S95Y04
- **Summary:** Sriram asked the team to post an update in the career-path feature channel once the build is deployed to Pluto and tested.

### 2026-12-15 — slack
- **Who:** JIRA Nudge Bot (#eng-releasemgmt)
- **Where:** https://betterworks.slack.com/archives/C43EBBLCV/p1797283207903209
- **Summary:** The Haven production release (v1.3962.0) includes Career Path stories behind flags: AI suggested roles (ENG-90420), Generate Path (ENG-91935), bridge-role add/remove, pin path, and the admin AI toggles for job skills and role recommendations (ENG-91217).

### 2026-12-15 — gmail
- **Who:** Zoom AI summary (PDP + Career Path Stand Up, 14 Dec)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884560869043846624
- **Summary:** The LLM-engine PRs are merged to main and the Talent API deploy is next. Harikrishnan signs off on 15 Dec and is out from 16 Dec, so the Pluto deploy must finish this week; Danish, Yogendra and Nitish release if Pankaj is away.

### 2026-12-23 — slack
- **Who:** Pankaj Lohmor
- **Where:** https://betterworks.slack.com/archives/C0BF3S95Y04/p1797948571288659
- **Summary:** Shared a spreadsheet of public job and career-ladder data for the post-break career path enhancements.

### 2026-12-23 — slack
- **Who:** Kate Malcolm, Sriram CS, Nataliia Savenko
- **Where:** https://betterworks.slack.com/archives/C0BF3S95Y04/p1797949579640459?thread_ts=1797948571.288659&cid=C0BF3S95Y04
- **Summary:** Spring career path scope tracked in EMPDVT-186 (job architecture variation, 1,000+ role catalogs, semantic skill matching, manager-created paths, email notifications). Sriram wants scope and architecture decided by 3rd week of January; project moves fully to the talent team in January; KTs after shutdown.

### 2026-12-23 — gmail
- **Who:** Zoom (PDP + Career Path Stand Up summary, 12-22)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885285854963598146
- **Summary:** Recurring stand-ups cancelled; knowledge transfer in first week of January; Nataliia created a Confluence enablement page (reviewed by Mary and Molly).

### 2026-12-23 — slack
- **Who:** JIRA Nudge Bot (#eng-releasemgmt)
- **Where:** https://betterworks.slack.com/archives/C43EBBLCV/p1798018549709549
- **Summary:** Haven v1.4044.0 production release includes ENG-90214 Career Path current-position change (flag ENG-85621_career_path).

### 2027-01-01 — slack
- **Who:** Sriram CS
- **Where:** https://betterworks.slack.com/archives/G012YC7KJG7/p1798763400134559
- **Summary:** New Year note to #betterworks_india lists PDP and Career Path among the marquee features delivered in 2026 (no new decision or action).
