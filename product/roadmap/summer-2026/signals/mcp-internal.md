# MCP Internal — Shipped, dogfooding

**Jira:** likely ENG-76815 "MCP - Internal Version" (status: Draft → **needs update to Done**)
**Owner:** Jason Bilyeu (JB) / App Platform · Nellie sponsor
**Status:** **SHIPPED 2026-05-06.** Not a Summer 2026 ranking item. Tracked here because it's a dependency for AI-201 (transcripts write-back) and AI Assistant.

## Signals

### 2026-06-29 — MCP V2 goals contract defined (4 tools; no bulk; Tier-1 default; PATCH-at-service-layer is the blocker)
**Source:** Zoom — "Goals and MCP" 2026-06-29 (UUID D637A051-8F78-45DF-B4C4-47F595B5C8D7). AI summary digested.
**Type:** scope-decision + architecture
**Owner-impact:** JB, Emerson, Nellie, Varnica, Lalit (consumer via Meetings "Create Goal")

V1 MCP tools deprecated → lightweight LLM-friendly endpoints (no raw public-API wrappers). **Four V2 goals tools for summer:** `list goals`, `update goal`, `goals get settings`, `create goal` — `goals get settings` built first. **No bulk ops** (deferred V3+); bulk delete excluded entirely (use Postman/API); no "get goal by ID" (filtered `list goals` avoids N+1); "check-in" terminology retired (use `update goal`). Permissions reuse existing internal-endpoint auth (no separate layer). **PATCH (not PUT) at the service layer is the longest outstanding backend task — Emerson owns; gates `update goal`.** Jira integration pattern: Jira MCP to pull, Betterworks MCP to write (no persistent mapping in V2). All tools Tier-1 (public) by default; tiered pricing → winter. Open: Kong rate-limiting spike (session-ID based).

**Implication for ranking:** This is the backend contract under [[ai-201-meeting-transcripts]]'s Meetings "Create Goal" / goal-recommendation cards — the PATCH gap is a shared dependency.

### 2026-06-29 — New project: Slackbot connector powered by MCP (Lalit exploring ownership)
**Source:** Zoom — "Lalit / Nellie 1:1" 2026-06-29 (UUID 25E15DB1-1035-4CA7-A37F-927A4D62ADFD). AI summary digested.
**Type:** scope-decision (new initiative)
**Owner-impact:** Lalit, Nellie

Nellie steered Lalit toward owning a **Slackbot connector powered by MCP** — internal-first for dogfooding, then scale to customers; a broken earlier version already exists. Lalit agreed to explore ownership. Related: Nellie sent the **MCP items inventory to clients for early feedback** (external socialization of MCP direction); a **notifications-batching UI** (building on Hung's digest-batching spike) is also now a Lalit deliverable.

**Implication for ranking:** Potential new owned initiative for Lalit beyond AI-201; watch for it needing its own Aha/Jira surface.

### 2026-05-06 — MCP Servers launched on all four internal envs
**Source:** [Slack #general](https://betterworks.slack.com/archives/C0298HV20/p1778093375442609) — Nellie LeMonier
**Type:** commitment-shipped
**Owner-impact:** All AI/Platform consumers

Live on Rainforest, Pluto, Orchard, Champagne. ChatGPT (web + desktop) and Claude Desktop connectors working. Champagne is read-only with limited tools; others have admin-level access. Direct URLs available for non-default clients.

### 2026-05-06 — Innovation contest, submissions due May 22
**Source:** [Slack #general](https://betterworks.slack.com/archives/C0298HV20/p1778093723529919) — Cassie Fulton Flores
**Type:** stakeholder-position
**Owner-impact:** Sales, CS, Product

Internal + customer use-case submission contest. Outputs feed Summer 2026 backlog scope.

**Implication for ranking:** Watch May 22+ for new MCP-driven feature candidates; may shift Summer mix.

### 2026-05-08 — MS Copilot gap confirmed
**Source:** [Slack #champagne-mcp-support](https://betterworks.slack.com/archives/C0B0Q5WBN0N/p1778263712105789) — Paul Agustin
**Type:** risk
**Owner-impact:** Sales, Raghu's enterprise prospects

MS Copilot does not support attaching external MCP servers today (product-level limitation, not MCP-spec). Most enterprise customers are MS-shop. Workarounds via Power Platform / Copilot Studio plugins exist but are not MCP.

**Implication for ranking:** Not a blocker, but a Sales/CS narrative gap. Track for release brief Open Questions.

### 2026-05-06 — JB's vision: public MCP = small user-level tools, separate from public API V2
**Source:** [Slack #pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1778090496972519) — Jason Bilyeu
**Type:** scope-decision
**Owner-impact:** Product, App Platform

> "Public API V2 is more for super-admin reports/reporting. Public MCP should be small, building-block user-level interactions — my goals, update progress, summarize direct reports. Separate controllers/modules; can share underlying services."

This is the architectural line for the **Public MCP Server** Summer commitment (distinct from the Internal shipped today).

**Implication for ranking:** Public MCP Server needs a Jira epic and a fixVersion — not currently surfaced in Nellie's epic list. **Aha gap to add.**

### 2026-05-07 — Active dogfooding pain points in #champagne-mcp-support
**Source:** [Slack #champagne-mcp-support](https://betterworks.slack.com/archives/C0B0Q5WBN0N/) — multiple
**Type:** risk (UX)
**Owner-impact:** App Platform

- UUID prompting: Claude asks user for UUID on first ask; should infer from auth (Maher: need `/me` tool capability)
- Auth loops in some flows (Nellie hit once, browser-tab confusion)
- Server-side errors on some queries (Raghu — resolved on re-auth)

**Implication for ranking:** Polish items for Public MCP launch; not blocking, but worth backlog-tracking.

### 2026-05-15 — slack
- **Who:** Bhargav Prajapati
- **Where:** [#pod-engage](https://betterworks.slack.com/archives/C05MZESVCTV/p1778843406338179)
- **Summary:** Created a custom New Relic MCP server for reading logs during debugging (PR #7 in engage-workspace); demonstrates internal MCP-server pattern spreading beyond Betterworks product into engineering tooling.

### 2026-05-18 — slack
- **Who:** Balram Agnihotri
- **Where:** [#pod-engage](https://betterworks.slack.com/archives/C05MZESVCTV/p1779094722648109)
- **Summary:** Created a new custom MCP server for Codecov and unified all MCP server locations in engage-workspace per VSCode guidelines (PR #9); extends the pattern of engineering-tooling MCP adoption beyond product features.

### 2026-05-22 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1779399619060769)
- **Summary:** PR #55 in public-api-mcp wires MCP log context into the service; JB continues active development on the shipped internal MCP server.

### 2026-05-29 — slack
- **Who:** Mary Makris
- **Where:** [#mktg-weekly-updates](https://betterworks.slack.com/archives/C09DP7MRB8X/p1780005055611429)
- **Summary:** PMM weekly update lists "MCP Server GTM Plan" as upcoming work — marketing planning for the shipped internal MCP server is now active alongside competitive docs (Lattice, UKG, Cornerstone).

### 2026-06-02 — slack
- **Who:** Eric Toner (relaying Nicholas VanKlompenberg, Sr People Ops Tech Partner, Jump Trading)
- **Where:** [#jumptrading-oppty](https://betterworks.slack.com/archives/C0ALYKNA6SF/p1780343722556079)
- **Summary:** Jump Trading prospect flagged "Native MCP and Talent Management features" as having high potential after a sales demo; noted role matching as a possible future fit; identified engagement branching logic and performance task delineation as gaps — strong external prospect validation of MCP.

### 2026-06-05 — slack
- **Who:** Mary Makris
- **Where:** #mktg-weekly-updates
- **Summary:** PMM weekly check-in lists "MCP Server GTM Plan" as upcoming work alongside competitive builds for Workday and Oracle.

### 2026-06-05 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19e939793d054869 — "Meeting assets for Nellie / Lalit - Roadmap priorities are ready!"
- **Summary:** Nellie confirmed public MCP data is shipped with only a small disclaimer task outstanding; JB's research indicates all tools can consolidate into one MCP server, with MCP beta evolving to expose REST endpoints for other tooling.

### 2026-06-09 — slack
- **Who:** Nellie LeMonier
- **Where:** [Group DM (Akhil Desai, Aakansha Srivastava, Nellie LeMonier, Lalit Maharana)](https://betterworks.slack.com/archives/C0B7Y7CRWJH/p1780945871914749)
- **Summary:** Product vision: extend AI Chat to support connecting to external MCP tools beyond Betterworks MCP, positioning BW as a "connective hub" that ingests and analyzes data from multiple sources — analogous to Claude's cross-tool experience but native within BW, without requiring Claude.

### 2026-06-12 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1781206572855129)
- **Summary:** Opened 4 coordinated PRs adding Core /api/llm-tools support (BetterWorks main PR #28660, public-api-mcp PR #57, helmfiles PR #934, dev-env PR #103) — active delivery on Public MCP Server.

### 2026-06-12 — slack
- **Who:** Sriram CS
- **Where:** [#hackathon-product-prep-temp](https://betterworks.slack.com/archives/C0B8526SM8U/p1781236005095859)
- **Summary:** Listed Betterworks MCP server as a pre-training topic for the upcoming hackathon/offsite alongside AI platform (Gemma, N8N, Embedding engine) and Integration platform tracks.

### 2026-06-17 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1781647406689859)
- **Summary:** Updated MCP search tools — renamed `size` → `limit` parameter (standards alignment), enforced max 50 cap, added Agent/LLM hints; Core PR #28666 and public-api-mcp PR #64 posted for review.

### 2026-06-24 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19ef592c2dbdfe94 — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Lalit/Nellie 1:1 (Jun 23): Nellie's action item to send inventory of MCP items to clients for early feedback — signals client-facing MCP readiness check is now in motion.

### 2026-06-26 — slack
- **Who:** Paul Agustin
- **Where:** [#champagne-mcp-support](https://betterworks.slack.com/archives/C0B0Q5WBN0N/p1782469277599309)
- **Summary:** Paul shared a detailed "Betterworks MCP Data Inventory — Scorecard KPIs" with JB and Nellie (prompted by Sean Godfrey use case), mapping 16 KPIs across live/simulated/not-exposed endpoints; surfaced 5 priority API asks: add `from_user_id` to `list_recognitions`, expose `completion_summary` on conversation deployments, fix `list_feedback` auth scope, add `completion_pct` to team/user objects, and build a `list_succession_plans` endpoint.

### 2026-07-02 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-feedback](https://betterworks.slack.com/archives/C08HR9851PS/p1782932413198439)
- **Summary:** JB opened PRs adding LLM Tool support to feedback-api (PR #682) and public-mcp (PR #76) with an initial `list_feedback` tool/endpoint — active delivery on Public MCP Server surface expansion.

### 2026-07-02 — slack
- **Who:** Nellie LeMonier
- **Where:** [#product](https://betterworks.slack.com/archives/C033TEH2T/p1782957275351269)
- **Summary:** Answered inbound question in #product: Betterworks MCP does not integrate with Pendo guides; provided two paths for customers — (1) bring your own LLM and prompt it with Pendo guide content via our MCP server, or (2) use BW AI Chat where customer-specific guidelines/prompt content can be stored natively.

### 2026-07-03 — slack
- **Who:** Balram Agnihotri
- **Where:** [#eng-ai-engineering-lab](https://betterworks.slack.com/archives/C08V0C3JRGE/)
- **Summary:** Flagged that GitHub repo `github.com/kalub92/betterworks-mcp` is being indexed as a public internet source by GPT — asked whether it is an internal tool. Raises IP/discoverability risk: public LLMs may surface internal MCP schema or capabilities to external users.

### 2026-07-06 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f38610c62f7d73 — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Nellie and Lalit discussed tactical items and goals for AI projects, including MCP-related items; meeting summary now available.

### 2026-07-07 — slack
- **Who:** Emerson Matthews
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1783373675800269)
- **Summary:** Emerson proposed auto-generating MCP server tool definitions and a Redocly documentation site combining OpenAPI specs for v1/v1.5/v2 customer-facing docs (ENG-43053); offered to demo ideas to the team.

### 2026-07-07 — slack
- **Who:** Aimie Lim
- **Where:** [#hr-pulse](https://betterworks.slack.com/archives/C0APX9835BN/p1783367479741089)
- **Summary:** HR Pulse session discussed MCP launch messaging strategy — avoid "MCP" jargon with ICPs, lead with outcomes; narrative arc outlined: frictionless adoption → data inferred skills → MCP collapsing walls between succession, L&D, performance, and career pathing; Jamie's "scaly fish" progression framing.

### 2026-07-06 — App Platform - Daily Standup (zoom)
**Source:** Zoom — "App Platform - Daily Standup" 2026-07-06 (UUID 25ACE9F7-3B57-4432-9DDE-6E113EE3C899)
**Type:** risk
**Owner-impact:** JB, Emerson

JB flagged a tool-explosion risk on MCP during a broader MCP-vs-Public-API-V2 architecture discussion: V2 can follow the normal 2-week release cadence, but MCP is expected to update near-instantly/programmatically, so the team needs to be deliberate about what gets added rather than letting anything in. Emerson is finishing a write-up covering both the MCP and V2 solutions for team review.

**Implication for ranking:** Direct governance signal for MCP scope discipline — worth folding into whatever "MCP items inventory" Nellie is building (see 2026-06-29 entry above) so the diligence bar is written down, not just verbally agreed.

### 2026-07-07 — App Platform QA & Product Acceptance (zoom)
**Source:** Zoom — "App Platform QA & Product Acceptance" 2026-07-07 (UUID 408D09A7-4FED-4723-B8C5-CBB925181736)
**Type:** open-question
**Owner-impact:** Nellie, Sanchit, Tejas, JB

MCP testing strategy remains informal: Sanchit found the NPX inspector doesn't surface the goals date-range filter (though the same prompt works fine via Claude), and the team punted the "NPX inspector vs. Claude, what's our pass/fail criteria" question to a dedicated Thursday strategy session (Nellie, Tejas, JB). Nellie is separately building an MCP tool inventory and a prompt/expected-response document, and plans a Rainforest test org with correct data to support proper MCP testing.

**Implication for ranking:** Testing-strategy formalization is now scheduled (Thursday) — good checkpoint to confirm whether it produces a written criteria doc, since QA capacity is currently just Nellie + Lalit splitting the ticket backlog manually.

### 2026-07-08 — slack
- **Who:** Emerson Matthews
- **Where:** [#pod-goals](https://betterworks.slack.com/archives/CTEDNQQLS/p1783453508896099)
- **Summary:** Emerson posted MVP Jira ticket list for MCP goal management to Nellie and Varnica: ENG-83695, ENG-83383, ENG-84574–84579 (8 tickets; mostly small due to code reuse).

### 2026-07-08 — slack
- **Who:** Nellie LeMonier
- **Where:** [#pod-goals](https://betterworks.slack.com/archives/CTEDNQQLS/p1783469907297459)
- **Summary:** Nellie added Emerson's list to her MCP inventory spreadsheet and scheduled a 3-person sync for tomorrow morning to align on scope.

### 2026-07-08 — slack
- **Who:** Jason Bilyeu, Emerson Matthews
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1783450807240479)
- **Summary:** JB proposed a "Quarterly Goal Prep" MCP prompt (review feedback, conversations, skills → suggest next-quarter goals); confirmed custom MCP prompts already supported in Rainforest; Emerson asked for a definition of "MCP workflow" vs. tool call for goal-suggestion scenarios.

### 2026-07-08 — MCP smoke tests scoped to a single example test in Quality Automation Services repo (zoom)
**Source:** Zoom — "OKR Team - Daily Standup" 2026-07-08 (UUID 9093DC61-F910-4628-9444-6B7F26C0E5AC)
**Type:** scope-decision
**Owner-impact:** Jason Bilyeu, Nellie, Tejas, Sanchit

MCP smoke tests will live in the Quality Automation Services repo under a new "MCP tests" folder; the original spike was renamed "MCP smoke test" to reflect its narrower scope. Approach settled on a single example test (the "Who Am I" tool) using a static public API token, using dynamic org creation if already available in the QA suite (Sanchit to verify). JB to write the example test plus a scheduled GitHub Action; Nellie to post the approach to the app-platform Slack channel for Tejas's feedback. OAuth flow testing for MCP was flagged as likely needing a separate spike given browser-interaction complexity.

**Implication for ranking:** this is the first concrete automated-test coverage plan for MCP tools — worth tracking as a dependency before broader MCP tool expansion.

### 2026-07-09 — Nellie's MCP tool inventory/design research shared with AI pod (zoom)
**Source:** Zoom — "AI Platform Product Acceptance" 2026-07-09 (UUID 85644A0C-818C-4E67-85E8-EF2383CC16E6)
**Type:** architecture
**Owner-impact:** Nellie, Tejas, Lalit

Nellie is researching MCP tool/framework design best practices (context engineering for AI agents, testing methodology) and built a spreadsheet inventorying current MCP tools, distinguishing deprecated wrapper tools ("Lisco"-prefixed) from new native tools (prefixed "Core," "conversation," or "goals"). She proposed a separate tool for team members rather than folding it into the existing search-teams tool, with pagination instead of returning all members at once for large teams. Nellie will share the spreadsheet and the underlying Anthropic design resources with Tejas and Lalit; Tejas will review after returning from the offsite.

**Implication for ranking:** the tool-inventory work is a precursor to any MCP tool consolidation/cleanup — relevant context for the next MCP-adjacent Jira grooming pass, though this is internal tooling housekeeping rather than a scored feature.

### 2026-07-10 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1783624483528149)
- **Summary:** Initiated repo rename from `public-api-mcp` → `public-mcp` via corp.betterworks.co PR #253 — signals ongoing repo housekeeping and consolidation of the public MCP surface.

### 2026-07-10 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-devops](https://betterworks.slack.com/archives/CHL819EM7/p1783626857381719)
- **Summary:** ECR deployment broken after repo rename — new repo name `public-mcp` not yet created in ECR registry (error: "The repository with name 'public-mcp' does not exist"); asked DevOps for guidance on whether a corp repo rename requires a separate ECR creation step.

### 2026-07-10 — slack
- **Who:** Mary Makris
- **Where:** [#marketing-ops-marketing-requests](https://betterworks.slack.com/archives/C0A2NBEDDHV/p1783631972278909)
- **Summary:** MCP Landing Page request submitted to Marketing Ops — Lucas wireframing the page (PMM draft linked); plan is an ungated product tour → Book a Demo/Qualified scheduler at end; email-only capture being tested on back end.

### 2026-07-10 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1783634835858379)
- **Summary:** Opened PR #78 in public-api-mcp to fix deprecated MCP tool names — active housekeeping ahead of public launch.

### 2026-07-10 — slack
- **Who:** Nellie LeMonier
- **Where:** [#ai-innovation-lab](https://betterworks.slack.com/archives/C0AML6FH22H/p1783645549047309)
- **Summary:** Slack launched native MCP support in Slackbot; Nellie tested connecting it to the Betterworks Rainforest MCP but the BW Slack instance does not yet support calling tools from Slackbot (possibly plan restriction); flagged Ash to investigate — potential path to the Slackbot/MCP connector Nellie steered Lalit toward on 2026-06-29.

### 2026-07-13 — slack
- **Who:** Lalit Maharana
- **Where:** [DM (self)](https://betterworks.slack.com/archives/D0B0W25MMV2/p1783912048564419)
- **Summary:** Week-of-Jul-13 focus plan slots Thu Jul 16 for "verify ENG-69839 Jira link; transition ENG-76815 → Done; create Public MCP Server epic if missing", and Fri Jul 17 for "decide whether to own MCP Slackbot v2; scope notifications-batching UI".

### 2026-07-15 — slack
- **Who:** Sudin Maharjan
- **Where:** [#pod-conversations](https://betterworks.slack.com/archives/CELP1R10D/p1784058944993189)
- **Summary:** Release v0.452.0 shipped to pre-prod and prod — includes "Fixed MCP user_id filtering" and "Fixed MCP question response value handling"; release also expands Organization Settings management APIs and improves Conversation service reliability.

### 2026-07-15 — slack
- **Who:** Aimie Lim
- **Where:** [#salesteam](https://betterworks.slack.com/archives/C04KBSK65/p1784054172021499)
- **Summary:** Bi-weekly sales content digest includes "Betterworks MCP Server: Performance Intelligence in ChatGPT, Claude, or Any AI Tool" as a product news item — active external marketing of the MCP capability to the sales team.

### 2026-07-15 — slack
- **Who:** Paul Agustin
- **Where:** [Group DM (Paul Agustin, Varnika Garg, Sharan, Gauri Thakur, Lalit Maharana)](https://betterworks.slack.com/archives/C0BD5B5KDJN/p1784084135657839)
- **Summary:** Paul Agustin added Lalit to capstone project GitHub repo (github.com/paulagustin-bw/capstone) — project leverages the Pluto MCP for engagement data; recognition data not yet accessible via MCP (flagged as gap).

### 2026-07-15 — slack
- **Who:** Brian Jacobs, Allie Collins, Doug Dennerline, Raj Sinkar, Ash Todd
- **Where:** [#ai-innovation-lab](https://betterworks.slack.com/archives/C0AML6FH22H/p1784050022738729)
- **Summary:** AI Core governance debate on agentic AI tools: Cowork being restricted/replaced; ChatGPT Work phased rollout proposed by JB — Phase 1 (48h) marketing access with no external connectors, Phase 2 (1–2 weeks) connector-by-connector approval, Phase 3 selective agentic actions. All MCP connectors subject to the same review process. Doug overruled cost concerns; JB confirmed all agentic tools including Cowork under the same governance umbrella. Signals increased internal scrutiny on MCP connector access controls.

### 2026-07-17 — slack
- **Who:** Aimie Lim
- **Where:** [#mktg-weekly-updates](https://betterworks.slack.com/archives/C09DP7MRB8X/p1784228456573119)
- **Summary:** MCP marketing deliverables fully launched — QA completed and all MCP launch assets shipped; coordinated with the public MCP Server LinkedIn announcement today.

### 2026-07-17 — slack
- **Who:** Emerson Matthews
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1784228335598349?thread_ts=1784162009.283619&cid=C01GYVBME90)
- **Summary:** Submitted fix PR public-api-mcp/pull/87 in the App Platform thread — active engineering work on MCP V2.

### 2026-07-17 — slack
- **Who:** Emerson Matthews
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1784237169347519)
- **Summary:** Posted PRs for MCP V2 "goal settings tool" — goals-api PR#904 and public-api-mcp PR#88; this is the first V2 goals tool to be built per the 2026-06-29 contract (goals get settings built first).

### 2026-07-17 — slack
- **Who:** Joy Johnson
- **Where:** [#mktg-weekly-updates](https://betterworks.slack.com/archives/C09DP7MRB8X/p1784246942725989)
- **Summary:** MCP Launch design assets complete — carousel and featured images done; Summer Campaign LinkedIn and display ads also delivered; coordinated marketing push around the MCP public announcement.

### 2026-07-17 — gmail
- **Who:** GaggleAMP (member-noreply@gaggleamp.com → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f6e75d3b89adda — "You have New Messages to Share on betterworks"
- **Summary:** GaggleAMP social-amplification request for a LinkedIn post announcing the Betterworks MCP Server publicly: "Today, we're introducing the Betterworks MCP Server, bringing Betterworks performance intelligence directly into ChatGPT, Claude, Microsoft Copilot, Gemini, and other MCP-compatible AI tools" — first confirmed external public announcement of the MCP product.

### 2026-07-21 — slack
- **Who:** Emerson Matthews
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1784579598067649)
- **Summary:** Emerson shared PRs for a goals-api and public-api-mcp refactor (removing unit tools, using raw label instead) — see PR descriptions for pros/cons. goals-api PR#909, mcp PR#92.

### 2026-07-22 — slack
- **Who:** Emerson Matthews
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1784661765553469)
- **Summary:** All original goal tools (ENG-83695, ENG-83383, ENG-84574–84579, ENG-84847) now at Ready for QA; goals-api endpoints released to prod. Flags: MCP+goals-api latency is fast but Claude Sonnet 5 (Low effort) is slow — worth testing other models; token usage unchecked but likely a concern; ambiguous prompts (e.g. "close out goals") need improved tool descriptions to prevent misinterpretation.

### 2026-07-22 — slack
- **Who:** Paul Agustin
- **Where:** [#tmp_betterbrain](https://betterworks.slack.com/archives/C0B7VHX4Y73/p1784688469586489?thread_ts=1784688469.586489&cid=C0B7VHX4Y73)
- **Summary:** Discovered goal weights not exposed via Betterworks MCP today; weights live in `report-weight` service area of goals-api (not wrapped as MCP tool) — would be a net-new tool request, not a config change. MCP still beta on internal envs only.

### 2026-07-28 — slack
- **Who:** Emad Ahmed (via Early Access Request bot)
- **Where:** [#early-access-requests](https://betterworks.slack.com/archives/C0AS5U6HWBU/p1785234491488049)
- **Summary:** Early Access request ENG-85247 submitted for NextGen Test Arcesium (Org ID 1607) to join the MCP Early Access Program; Nellie LeMonier invited this customer — they were the original driver for building MCP and had previously built a private/public-key workaround; timeline requested ASAP.

### 2026-07-28 — slack
- **Who:** Cheau-Long Ng
- **Where:** [#pod-analytics](https://betterworks.slack.com/archives/C016U7X79UL/p1785210948021229)
- **Summary:** Merged PRs adding foundation for analytics MCP tools: 4 new endpoints in data-api (/analytics/metrics, /analytics/recommendations, /analytics/search, /analytics/narratives), plus a new analytics schema migration (090_analytics) in warehouse-db; more changes expected over the next 2 sprints.

### 2026-08-04 — slack
- **Who:** Holly Wenneson
- **Where:** [#early-access-requests](https://betterworks.slack.com/archives/C0AS5U6HWBU/p1785787760105469)
- **Summary:** Early access request submitted for Sinclair (Org ID 1591) to verify MCP functionality in their NextGen test environment (ENG-85629 "Sinclair NextGen Test - MCP Enablement"); routed to AI Platform pod — second named customer after Arcesium (Jul 28) now in the MCP early access queue.

### 2026-08-05 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1785879999259509)
- **Summary:** Triggered deployment of Public MCP to version 0.72.0 in internal environments via PR #108 (github.com/BetterWorks/public-api-mcp/pull/108).

### 2026-08-05 — slack
- **Who:** Jason Bilyeu
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1785880812706469)
- **Summary:** Confirmed MCP 0.72.0 release complete across all internal environments; verified the new `talent_list_profile_skills` tool works correctly in champagne.

### 2026-08-11 — slack
- **Who:** Nellie LeMonier
- **Where:** [#champagne-mcp-support](https://betterworks.slack.com/archives/C0B0Q5WBN0N/p1786399853474379)
- **Summary:** Nellie announced a new ChatGPT connector "Betterworks Champagne Beta V2" including goal creation and update capabilities; a new app was required because ChatGPT failed to read the latest MCP tool definitions; Michelle Wu flagged the root issue.

### 2026-08-12 — slack
- **Who:** Jason Bilyeu
- **Where:** [#eng-releasemgmt](https://betterworks.slack.com/archives/C43EBBLCV/p1786503011484569)
- **Summary:** ENG-84586 "Core MCP Tool | List Team Members" shipped to production in Betterworks v1.290.1 (App Platform pod).

### 2026-08-13 — slack
- **Who:** Victor Chen
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1786571403475239)
- **Summary:** Victor Chen updated the AC for goals-api-mcp and submitted a fix for ENG-84578: goals-api PR#930 and public-api-mcp PR#114 — active delivery on MCP V2 goals contract; Nellie LeMonier cc'd.

### 2026-08-14 — slack
- **Who:** Paul Agustin
- **Where:** [#product](https://betterworks.slack.com/archives/C033TEH2T/p1786655573207919?thread_ts=1786655360.653929&cid=C033TEH2T)
- **Summary:** Suggested PowerBI + Copilot as a potential Betterworks MCP use case — if PowerBI has an MCP connector through Copilot Studio, it could be tested to verify BW MCP accessibility via Microsoft Copilot, extending the reach of the MCP surface.

### 2026-08-19 — slack
- **Who:** Zapier MQL bot
- **Where:** [#mql-ent-emea-3](https://betterworks.slack.com/archives/C09D015BG58/p1787124679324779)
- **Summary:** Mirna Victor (Global Talent Manager, Aramex, ICP fit 7) converted to MQL via betterworks.com/magazine/betterworks-mcp-server — external inbound interest from a talent leader driven by the MCP server marketing content.

### 2026-08-25 — slack
- **Who:** Mollie Barz
- **Where:** [#salesteam](https://betterworks.slack.com/archives/C04KBSK65/p1787597299477829)
- **Summary:** Summer '26 Release internal e-learning (Betterworks University) now live, covering MCP Server Beta under AI & Platform; GTM enablement sessions scheduled 8/27 + 9/2 — PMs to demo live and answer questions.

### 2026-09-01 — slack
- **Who:** Drew Diaz
- **Where:** [#oppty_tungstenautomation](https://betterworks.slack.com/archives/C0BNCH06P47/p1788217028938079)
- **Summary:** Tungsten Automation (2,200 employees, 32+ countries) uses Forge as their internal MCP connecting systems to Claude; after a second demo they want clarity on Forge↔Betterworks MCP interop, PII/sensitive-data protection, role-based access controls, and global data privacy — Drew tagged Nellie, Brian Jacobs, Paul Agustin seeking Product and InfoSec guidance before the next follow-up.

### 2026-09-01 — gmail
- **Who:** Nellie LeMonier, Lalit Maharana (Zoom AI summary)
- **Where:** Email thread 1a05d6279eaa57ce — "Meeting assets for Lalit / Nellie 1:1 are ready!"
- **Summary:** Nellie assigned Lalit to own engineering of MCP tools and prompts for Performance Partner (AI221 GA); plan to inventory existing AI features and convert into context-aware MCP tools (feedback writing, goal writing, skill recommendations); skill gap analysis prototype also flagged as MCP tool candidate.

### 2026-09-03 — slack
- **Who:** Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C0BEMU079J7/p1788392014242119
- **Summary:** Nellie proposed in #pod-ai-chat that Slack/Teams integration via Slack MCP belongs in Performance Partner's initial release — reasoning: shallow feedback context today (only Betterworks goals/feedback), Jason Zhang's POC proves it works, enterprise data governance story; suggested two-layer consent (super-admin enables → user opts in), and noted the pattern could extend to Gmail/Outlook/Aha/Monday/Asana MCP connectors.

### 2026-09-09 — gmail
- **Who:** Nellie LeMonier, Lalit Maharana (Zoom AI summary)
- **Where:** Email thread 1a087871a0ab0e69 — "Meeting assets for Performance Partner tools for winter are ready!"
- **Summary:** Zoom session (2026-09-09): Nellie and Lalit discussed MCP development in the context of Performance Partner tools for winter; full meeting assets now available for review.

### 2026-09-22 — gmail
- **Who:** Nellie LeMonier (session host), Betterworks engineering org
- **Where:** [Zoom email — "Meeting assets for MCP Tool & Prompt Training Session 1 are ready!"](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1877055024060937019)
- **Summary:** Zoom AI summary and action items ready for MCP Tool & Prompt Training Session 1 led by Nellie.

### 2026-09-22 — gmail
- **Who:** Nellie LeMonier
- **Where:** [Email — "MCP Tool & Prompt Training Session 1" recording](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1877059661641110622)
- **Summary:** Nellie distributed the recording link for MCP Tool & Prompt Training Session 1 to broad engineering org (~90 recipients).

### 2026-09-22 — gmail
- **Who:** Nellie LeMonier, Lalit Maharana (Zoom meeting)
- **Where:** [Zoom email — "Meeting assets for Lalit / Nellie 1:1 are ready!"](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1877042996754450410)
- **Summary:** Lalit/Nellie 1:1 covered MCP training session status and Phase 1.5 updates.

### 2026-09-23 — gmail
- **Who:** Nellie LeMonier
- **Where:** [Calendar invite — "Lalit/Nellie TB on MCP Tools & Prompts"](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1877100612583603268)
- **Summary:** Nellie scheduled follow-up touchbase on MCP Tools & Prompts for Wed Sep 23 7–7:30pm IST.

### 2026-09-23 — gmail
- **Who:** Jason Bilyeu (Confluence author)
- **Where:** [Confluence weekly digest](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1877100444805315211)
- **Summary:** Confluence weekly digest surfaced JB's "LLM-friendly JSON Format Spec + Examples" and "REST endpoint pattern guide" — relevant to MCP tool authoring standards.

### 2026-09-23 — gmail
- **Who:** Lalit Maharana, Nellie LeMonier (Zoom meeting)
- **Where:** [Zoom email — "Meeting assets for Lalit/Nellie TB on MCP Tools & Prompts are ready!"](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1877129782136183879)
- **Summary:** Zoom meeting assets delivered for the Lalit/Nellie MCP Tools & Prompts touchbase; summary indicates the meeting focused on the approach for MCP prompts.

### 2026-09-24 — slack
- **Who:** Jason Zhang, Ryan Mulready, Jason Bilyeu
- **Where:** [#pod-ai-chat](https://betterworks.slack.com/archives/C0BEMU079J7/p1790196026390699)
- **Summary:** Jason Zhang built out the MCP prompt endpoint (prompts/list and prompts/get via public-api-mcp server); JB confirmed prompts should be independently listable/executable from Claude or ChatGPT; design decision to not mirror MCP spec 1:1 to prevent system API exploitation via prompt introspection.

### 2026-09-30 — slack
- **Who:** Nellie LeMonier
- **Where:** [#eng-mcp](https://betterworks.slack.com/archives/) — 2026-09-30 18:33–18:35 IST
- **Summary:** Nellie shared recording from 2nd MCP training workshop (passcode shared in channel) and announced a technical deep-dive call with JB for Thursday Oct 1 at 7 AM PST / 8:30 PM IST (recorded for those who can't attend).

### 2026-09-30 — slack
- **Who:** Aditya Maliyan
- **Where:** [#pod-feedback](https://betterworks.slack.com/archives/) — 2026-09-30 16:57 IST
- **Summary:** PR review requests for feedback-api/pull/775 and public-api-mcp/pull/125 shared with team for review.

### 2026-10-19 — slack
- **Who:** Nellie LeMonier
- **Where:** [DM Nellie ↔ Lalit](https://betterworks.slack.com/archives/D0B1DFSV5SR/p1792377487005029)
- **Summary:** Nellie asked Lalit to scope ENG-89357 to Conversations only, create separate Feedback and Recognition MCP epics and move tickets, and add "create recognition" tool as a story under the new Recognition epic (update/delete recognition low priority).

### 2026-10-19 — gmail
- **Who:** Paul, Lalit Maharana (Zoom meeting)
- **Where:** [Zoom email — "Meeting assets for Paul / Lalit are ready!"](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879484731278654734)
- **Summary:** Zoom recap of Paul/Lalit sync focused on status of MCP tools and the PM workflow guide.

### 2026-10-20 — slack
- **Who:** Nellie LeMonier, Jason Bilyeu
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1792428266681249?thread_ts=1792428266.681249&cid=C01GYVBME90)
- **Summary:** Nellie asked whether the Betterworks MCP can be added to Copilot; JB replied that it's just an MCP config entry pointing at the Rainforest `mcp-beta` endpoint.

### 2026-10-20 — slack
- **Who:** Hung Truong
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1792445776067209)
- **Summary:** Hung offered to also pick up ENG-88893 (spike: make MCP tools work with org-customized module names).

### 2026-10-20 — slack
- **Who:** Nellie LeMonier (to Eden Owen, Lalit)
- **Where:** [Group DM Eden/Nellie/Lalit](https://betterworks.slack.com/archives/C0BMJA3T796/p1792423283865009)
- **Summary:** Nellie wants a reusable Jira template (or Confluence page / Rovo skill) for MCP tool and MCP prompt tickets.

### 2026-10-20 — slack
- **Who:** Ryan Mulready
- **Where:** [#pod-app-platform](https://betterworks.slack.com/archives/C01GYVBME90/p1792417690091259)
- **Summary:** public-api-mcp PR #134 refactors MCP index.ts into reusable functions; requested a deep review.

### 2026-10-20 — slack
- **Who:** Ryan Mulready (to Jason Zhang)
- **Where:** [#pod-ai-chat](https://betterworks.slack.com/archives/C0BEMU079J7/p1792440865866149)
- **Summary:** agent-runtime PR #154 passes the real MCP tool error response back to the LLM so it can self-correct.

### 2026-10-20 — gmail
- **Who:** Nellie LeMonier (via Aha)
- **Where:** [Aha update — AI-233](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879532791811908827)
- **Summary:** Nellie updated Aha feature AI-233 "AI Modules - MCP Tools & Prompts" (status Pre-Planning).

### 2026-10-20 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** [ENG-88948 thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878291673571358501)
- **Summary:** ENG-88948 (Feedback summary tool for MCP) rolled from Sprint 296 into Sprint 297.

### 2026-10-21 — slack
- **Who:** Ryan Mulready
- **Where:** [#pod-app-platform](https://github.com/BetterWorks/public-api-mcp/pull/143) — 2026-10-20 22:45 IST
- **Summary:** Opened public-api-mcp PR #143, which adds structuredOutput to LLM tool responses, and asked for review.

### 2026-10-21 — slack
- **Who:** Justine OConnell (reactions from Allie Collins, Cassie Fulton Flores)
- **Where:** #general — 2026-10-21 18:22 IST
- **Summary:** At UNLEASH Paris, Rhys Kirby's session drew 180+ attendees to an overflowing room and the MCP visuals and videos were a highlight (12 meetings booked onsite). This is external market interest in Betterworks MCP.

### 2026-10-22 — slack
- **Who:** Jason Bilyeu
- **Where:** #pod-app-platform / #pod-ai-chat — 2026-10-21 19:29–23:34 IST
- **Summary:** MCP PRs up: new @api_mcp decorator in Core (ENG-89758, BW #28910), generated tools from updated docs (public-api-mcp #149), outputSchema support (ENG-89771, #151), tool-list pagination (ENG-86537, #152) — needs agent verification before merge.

### 2026-10-22 — slack
- **Who:** Nellie LeMonier
- **Where:** #prod-squad, #eng-mcp — 2026-10-22 04:52 IST
- **Summary:** Published MCP Tools user-story template (Confluence) as the new standard for all teams ahead of Winter MCP GA; retrofits of existing tools will follow.

### 2026-10-22 — slack
- **Who:** Nellie LeMonier
- **Where:** Group DM (Kate Malcolm, Viktoriia Bondareva, Nataliia Savenko, Nellie, Lalit) — 2026-10-21 19:25 IST
- **Summary:** Added Lalit as the person tracking MCP tools being added across modules.

### 2026-10-22 — slack
- **Who:** Jason Zhang, Ryan Mulready
- **Where:** #pod-ai-chat — 2026-10-22 05:00–18:40 IST
- **Summary:** Chat page-context design: Haven to export accepted routes (haven PR #7146); MCP server serves them as a resource (/resources/haven-routes.md) plus new tools so agent-runtime can fetch the record the user is viewing.

### 2026-10-22 — slack
- **Who:** Hemant Kumar (to Lalit)
- **Where:** DM Hemant/Lalit — 2026-10-22 10:54 IST
- **Summary:** Hemant is involved in Engage MCP tools but only has development status, no visibility into wider plan.

### 2026-10-22 — gmail
- **Who:** Ankit Sharma (via Jira)
- **Where:** [ENG-89918 thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879738329699004110)
- **Summary:** SPIKE ENG-89918 (Permissions and MCP patterns for AI features) moved Draft → Ready for Refinement; Part A write-up compares how services expose MCP tools and how permissions work.

### 2026-10-22 — gmail
- **Who:** Ankit Sharma (via Jira)
- **Where:** [ENG-88948 thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878291673571358501)
- **Summary:** ENG-88948 (Feedback summary tool for MCP) moved In Progress → On Hold.

### 2026-10-23 — slack
- **Who:** Jason Bilyeu
- **Where:** #pod-app-platform — 2026-10-22 22:33 – 2026-10-23 03:01 IST
- **Summary:** public-api-mcp PRs up: remove deprecated MCP tools (ENG-89957, #154), security library upgrades (ENG-89962, #160), MCP system instructions (ENG-89915, #161).

### 2026-10-23 — slack
- **Who:** Ryan Mulready
- **Where:** #pod-ai-chat — 2026-10-23 01:03 IST
- **Summary:** ENG-89361 PR stack to add Haven route tools to public-api-mcp (SDK dep + GitHub Packages auth #155, local tool support #156, ...); nothing live until PR #3.

### 2026-10-23 — slack
- **Who:** Martha Rankins
- **Where:** #pod-app-platform — 2026-10-23 19:04 IST
- **Summary:** Updating core tool descriptions for MCP GA (ENG-89629, ENG-89649) — BetterWorks PR #28913.

### 2026-10-23 — slack
- **Who:** Viktoriia Bondareva
- **Where:** Group DM (Kate Malcolm, Viktoriia, Nataliia Savenko, Nellie, Lalit) — 2026-10-22 20:25 IST
- **Summary:** Shared light draft for Talent MCP (succession) defining AI tools to find best-fit successors; requested comments in doc.

### 2026-10-23 — slack
- **Who:** Ankit Sharma
- **Where:** #pod-ai-platform — 2026-10-22 20:25 IST
- **Summary:** ENG-89918 permissions findings posted to ticket (how tools are exposed over MCP, current permissions, proposed path for feedback summary); now drafting MCP building-block (tools/prompts/tasks/skills) recommendations per AI use case.

### 2026-10-23 — gmail
- **Who:** Martha Rankins (via Jira)
- **Where:** [ENG-88105 thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1876553198002044755)
- **Summary:** ENG-88105 (AI Modules - MCP Tools & Prompts) moved Draft → In Progress.

### 2026-10-26 — gmail
- **Who:** Ankit Sharma (Jira notification)
- **Where:** [ENG-89918 SPIKE: Permissions and MCP patterns](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879738329699004110)
- **Summary:** Ankit posted Part B of the MCP permissions/patterns spike ("MCP building blocks" — tools, prompts, tasks, skills), following Part A on how services expose MCP tools and how permissions work.

### 2026-10-27 — slack
- **Who:** Ankit Sharma
- **Where:** #pod-ai-platform — 2026-10-27 11:25 IST
- **Summary:** Shared artifacts from today's call on exposing AI services via MCP: (1) exposing tools and LLM services such as feedback summary through MCP, (2) MCP building blocks — tools vs. prompts vs. skills vs. tasks and client support.

### 2026-10-27 — slack
- **Who:** Viktoriia Bondareva
- **Where:** Group DM (Kate Malcolm, Viktoriia, Nataliia Savenko, Nellie, Lalit) — 2026-10-26 22:07 IST
- **Summary:** Defined Talent MCP v1 scope in ENG-89859 (Talent | MCP Tools & Prompts v1 – Succession), updated the ideas doc, and drafted stories starting with talent_get_job_profile_skills.

### 2026-10-27 — gmail
- **Who:** Viktoriia Bondareva
- **Where:** [Invitation: Talent MCP tool sync](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880209968751435653)
- **Summary:** Talent MCP tool sync scheduled Fri Oct 30, 8–8:30 PM IST with Lalit, Nellie, Kate Malcolm (cc Nataliia).

### 2026-10-27 — gmail
- **Who:** Jason Zhang
- **Where:** [Invitation: Performance Summary MCP tools Discussion](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880177822946551676)
- **Summary:** Performance Summary MCP tools discussion held Oct 27 10:30–11:15 IST (Aakansha, Ankit, Hemant, Okan; cc Lalit, Cheau, Sagar, Nellie).

### 2026-10-28 — slack
- **Who:** Jason Bilyeu
- **Where:** #pod-app-platform — 2026-10-27 23:46 IST
- **Summary:** PRs up for MCP OAuth scope support (ENG-90003, ENG-90004) in Core and public-api-mcp.

### 2026-10-28 — slack
- **Who:** Nellie LeMonier / Martha Rankins
- **Where:** #eng-mcp / #pod-app-platform — 2026-10-28 01:29–05:20 IST
- **Summary:** MCP GA work in sprint: module icons for Core MCP tools (ENG-90009, PR open; Nellie pushing Gauri to confirm material-symbols icons) and Core tool description updates (ENG-89629/89649).

### 2026-10-28 — slack
- **Who:** Ryan Mulready
- **Where:** #pod-ai-chat — 2026-10-28 18:31 IST
- **Summary:** New MCP prompt "Draft Conversation Responses" is the first requiring arguments; BetterAI Chat needs a new input UX for argument prompts.

### 2026-10-28 — slack
- **Who:** Jason Zhang
- **Where:** #pod-ai-chat — 2026-10-28 04:47 IST
- **Summary:** agent-runtime connects to rainforest public-api-mcp via public endpoint (services/mcp-beta/mcp); asked JB to confirm same pattern for orchard/pluto/champagne.

### 2026-10-28 — slack
- **Who:** Emad Ahmed / Nellie LeMonier; Rhys Kirby
- **Where:** #signaturesupport — 2026-10-27 20:31–21:02 IST; #product — 2026-10-27 23:40 IST
- **Summary:** HelloFresh wants a native Gemini MCP connection path (docs only cover Claude/ChatGPT/CLI; Nellie: any MCP-capable AI works); EMEA sales asked whether MCP actions have an audit log.

### 2026-10-28 — slack
- **Who:** Ankit Sharma
- **Where:** DM with Ankit Sharma — 2026-10-28 10:37 IST
- **Summary:** Asked Lalit to review the MCP artifacts, then set up a discussion to finalize implementation.

### 2026-10-28 — gmail
- **Who:** Ankit Sharma / Automation for Jira (Jira notifications)
- **Where:** [ENG-89918 SPIKE: Permissions and MCP patterns](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879738329699004110) · [ENG-88105 AI Modules - MCP Tools & Prompts](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1876553198002044755)
- **Summary:** ENG-89918 pointed at 2 SP; ENG-88105 rolled-up points grew 11 → 14.

### 2026-10-29 — gmail
- **Who:** Lalit, Nellie, Ankit Sharma, Jason Zhang (Zoom AI summary) + Jira
- **Where:** [Meeting assets for AI Platform - Refinement](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880357373642414589) · [ENG-88948 Implement Feedback summary tool for mcp](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878291673571358501)
- **Summary:** The team decided Feedback Summary ships as an MCP prompt (a slash command taking user, date range and additional instructions), not a long-running tool, to avoid timeout and polling problems. Permissions are scoped through the existing feedback tools. ENG-88948 moved On Hold → In Progress.

### 2026-10-29 — gmail
- **Who:** Ankit Sharma (Jira notification)
- **Where:** [ENG-89918 SPIKE: Permissions and MCP patterns](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879738329699004110)
- **Summary:** ENG-89918 moved In Progress → Code Review. In a Slack DM (12:57 IST), Ankit asked Lalit whether to move it to Product Acceptance.

### 2026-10-29 — slack
- **Who:** Jason Bilyeu / Martha Rankins
- **Where:** #pod-app-platform — 2026-10-29 00:46–02:00 IST
- **Summary:** PR #168 adds the MCP Tool Developer Guide and Skill (ENG-90005); Lalit shared it with Varnika. Martha re-requested review on PR #153 (Core tool icons and descriptions: ENG-90009/89629/89649).

### 2026-10-29 — slack
- **Who:** Jason Bilyeu / Jason Zhang / Sudin Maharjan
- **Where:** #pod-ai-chat — 2026-10-28 23:11 – 2026-10-29 02:30 IST; #pod-ai-platform — 2026-10-29 02:32 IST
- **Summary:** New stories ENG-90220/90222 cover the upgrade to MCP 2.x, kept backward-compatible with agent-runtime. MCP pen testing is Orchard-only. agent-runtime PRs #183/#184 configure the internal MCP endpoint. Champagne MCP is still returning "Server not initialized".

### 2026-10-29 — gmail
- **Who:** Jason Bilyeu, Nellie, Martha Rankins (Zoom AI summary)
- **Where:** [Meeting assets for App Platform - Daily Standup (Oct 28)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880308163904004790)
- **Summary:** OAuth scope stories are finalized behind an MCP env flag that defaults to off. The icon story should use material-symbols via Iconify. Custom roles phase 1 was pushed to spring; Lalit is to review the custom-roles UI.

### 2026-10-29 — gmail
- **Who:** Lalit Maharana / Varnika Garg (Zoom AI summary)
- **Where:** [Meeting assets for Varnika / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880381744483345015)
- **Summary:** Goals MCP plan: Varnika will review the tool developer guide and explore wrapping the progress-update/comment API as a goals check-in tool. She will define goals custom-role permissions by Monday. Goal suggestions may slip to spring because of the Dec 15 shutdown.

### 2026-10-30 — gmail
- **Who:** Victor Chen (Jira notification)
- **Where:** [ENG-89357 NextGen Conversation | MCP Tools & Prompts for Conversation](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879865210523196639)
- **Summary:** ENG-89357 moved Draft → In Progress, and its story points went from 5 to 6.

### 2026-10-30 — slack
- **Who:** Nellie LeMonier
- **Where:** #product — 2026-10-30 04:17 IST (reply to Rhys Kirby)
- **Summary:** The Gemma 4 model, due by Nov 15, will support all 31 platform languages. MCP tool calls are logged in New Relic with 30-day retention. Winter adds observability and traceability for MCP tool calls from BetterAI chat.

### 2026-10-30 — slack
- **Who:** Jason Bilyeu
- **Where:** #pod-app-platform — 2026-10-30 03:29 IST
- **Summary:** JB opened PR #247 in quality-automation-services for ENG-90291. It adds schema validation test support and schema tests for all core tools.

### 2026-11-02 — gmail
- **Who:** Ankit Sharma (via Jira)
- **Where:** [ENG-88948 mention thread](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878468820025391906)
- **Summary:** ENG-88948 (Feedback summary tool for MCP) back In Progress; Ankit confirms implementation will proceed on the architecture proposed in the shared Claude artifact.

### 2026-11-02 — gmail
- **Who:** Zoom AI summary — Lalit, Neeraj Mohan
- **Where:** [Meeting assets: Neeraj / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880750286337113866)
- **Summary:** MCP now GA with monthly tool rollouts independent of seasonal releases; pods own their tools via the MCP Tool Developer Guide; Neeraj to draft conversations + feedback tools within ~2 days and update the tracking sheet, Paul to review.

### 2026-11-10 — slack
- **Who:** Kari Yamin (with replies from Suzanne Valdez, Cassie Fulton Flores, BetterBrain)
- **Where:** #product — 2026-11-10 03:45 IST
- **Summary:** Customer asked for an MCP one-pager and pricing. Cassie confirmed GA comes in Winter, the current beta stays free in the Foundation and Talent Intelligence packages, and a 3rd advanced-AI package (MCP+, BetterAI Assistant, coaching) is still being defined. BetterBrain said it could not verify status or pricing from its sources.

### 2026-11-10 — slack
- **Who:** Ankit Sharma
- **Where:** #pod-ai-platform — 2026-11-10 15:06 IST
- **Summary:** PR to add the feedback summary prompt to MCP (public-api-mcp #140) is up for review.

### 2026-11-10 — slack
- **Who:** Ryan Mulready
- **Where:** #pod-app-platform — 2026-11-09 19:54 IST
- **Summary:** PR to improve MCP completion performance and handling of filters and pagination (public-api-mcp #186) is up for review.

### 2026-11-10 — slack
- **Who:** Jason Zhang
- **Where:** #pod-ai-chat — 2026-11-10 00:30 IST
- **Summary:** Praised Ryan's server-defined prompt-args form and proposed changing the final send step (Haven render → agent-runtime prompts/get flow) before more MCP prompts adopt it.

### 2026-11-10 — slack
- **Who:** Nellie LeMonier (approver, via early-access bot)
- **Where:** #early-access-requests — 2026-11-10 05:51 IST
- **Summary:** MCP EAP request for Exeltis (ENG-90729) approved.

### 2026-11-10 — slack
- **Who:** Lalit Maharana
- **Where:** DM with Varnika Garg — 2026-11-10 09:32 IST
- **Summary:** Lalit asked Varnika to block time with Nellie on MCP tools on Nov 11.

### 2026-11-10 — gmail
- **Who:** Nellie LeMonier (Confluence)
- **Where:** [Connected Intelligence (MCP GA Release) | Feature Documentation](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881439025274380753)
- **Summary:** Nellie mentioned Lalit in the Winter 2026 MCP GA feature documentation page.

### 2026-11-10 — gmail
- **Who:** Nellie LeMonier (Jira)
- **Where:** [ENG-89996 NextGen Recognition | MCP](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881431467129610564)
- **Summary:** Nellie updated ENG-89996 and added a comment; the summary moved between the "Write recognition tool" and "Manage recognition tool" titles.

### 2026-11-11 — slack
- **Who:** Nellie LeMonier
- **Where:** [#champagne-mcp-support](https://betterworks.slack.com/archives/C0B0Q5WBN0N/p1794319207659429?thread_ts=1793823472.208849&cid=C0B0Q5WBN0N) — 2026-11-10 19:30 IST
- **Summary:** Nellie shared the updated Winter MCP GA plan with Mary Makris: shipped items, above-the-line items, and stretch goals. Winter preview is Dec 9 and official release is Jan 12. She asked whether what is on Champagne now could ship as GA in November. Mary will review with Cassie and Mollie.

### 2026-11-11 — slack
- **Who:** Paul Agustin
- **Where:** [Group DM with Varnika, Nellie, Lalit](https://betterworks.slack.com/archives/C0CGUU7MPLH/p1794399414959009) — 2026-11-11 17:46 IST
- **Summary:** All 7 Meetings MCP tools and 5 prompts are built and tested, but only enabled on Rainforest. Production is blocked by: (1) Phase 0 participation checks (ENG-89242–89245, needs Meetings Pod; write tools could hit other users' 1:1s, which Lalit flagged), (2) Rainforest, Champagne, and QA validation (not started), and (3) 1:1 editing-rules decisions for Varnika.

### 2026-11-11 — gmail
- **Who:** Zoom AI summary — Nellie LeMonier, Jason Bilyeu, Jason Zhang, Ryan Mulready, Cheau-Long Ng
- **Where:** [Meeting assets: Cross team sync on AI Chat (Nov 10)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881499729976073095)
- **Summary:** JB is worried about the December deadline for MCP tool changes; the December shutdown leaves about 3 sprints. He pushed back on tool sprawl in the GA list. Nellie will check with Neeraj on capacity and hold a per-tool public/internal/sub-agent review. Separately, Gemma is losing context across tool calls in Rainforest, and JZ will test a reasoning model.

### 2026-11-11 — gmail
- **Who:** Zoom AI summary — Lalit, Nellie LeMonier
- **Where:** [Meeting assets: Lalit / Nellie 1:1 (Nov 10)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881487659958468488)
- **Summary:** Reviewed MCP GA tiering. Conversation tools, goals, and performance summary are in focus, and Nellie will mark "get summary"/"generate summary" as tier-1 prompts. Lalit will review the GA doc and meet Neeraj on CFR tools.

### 2026-11-11 — gmail
- **Who:** Zoom AI summary — Lalit, Neeraj Mohan
- **Where:** [Meeting assets: Neeraj / Lalit (Nov 11)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881554905896154391)
- **Summary:** Winter MCP order is employee use cases, then manager, then admin later. Plan is 5–10 tools per quarter with monthly rollouts of 1–3. CRUD operations will be combined into single use-case tools. Conversation tool is done, feedback tool is pending with Aditya, and the recognition tool has no owner yet (Neeraj to ask Pankaj). A Better AI orchestrator/sub-agent model depends on Ankit's feedback-summary POC.

### 2026-11-11 — gmail
- **Who:** Neeraj Mohan, Pankaj Lohmor (Jira)
- **Where:** [ENG-89996 NextGen Recognition | MCP | Manage recognition tool](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881431467129610564) · [ENG-88118 Conversation Prompt mention](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881554999192178443)
- **Summary:** Neeraj asked Pankaj in ENG-89996 whether he has bandwidth for the recognition tool, and Pankaj replied. Neeraj also @-mentioned Lalit on ENG-88118 ("Draft my answers for this conversation" prompt) asking him to check it.

### 2026-11-11 — gmail
- **Who:** Ankit Sharma (Jira); Nellie LeMonier and Neeraj Mohan (calendar)
- **Where:** [ENG-88948 Implement Feedback summary tool for mcp](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878291673571358501) · [Accepted: CFR MCP Winter Release](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881543873146165546)
- **Summary:** ENG-88948 (feedback summary MCP tool) moved In Progress → On Hold, in line with the sub-agent refactor discussion. Nellie and Neeraj accepted Lalit's CFR MCP Winter Release call (Nov 11, 21:00 IST).

### 2026-11-12 — slack
- **Who:** Varnika Garg
- **Where:** [DM with Lalit](https://betterworks.slack.com/archives/D0B2L15AY2W/p1794416218587789)
- **Summary:** Varnika's exploration of new Goals MCP tools is paused. The dev she needed was on PTO and she is now out herself, so it resumes when she is back (Nellie's email says Nov 21).

### 2026-11-12 — slack
- **Who:** Ankit Sharma
- **Where:** [#pod-recognition thread](https://betterworks.slack.com/archives/C0BHQA9EJSU/p1794482872464929?thread_ts=1794482872.464929&cid=C0BHQA9EJSU)
- **Summary:** While building the recognition MCP response (ENG-90226), Ankit found that hashtag names can contain `;`, which collides with the `;`-joined flattened output. He asked whether that is intentional before adding escaping (5 replies in thread).

### 2026-11-12 — gmail
- **Who:** Zoom AI summary — Lalit, Neeraj Mohan, Nellie LeMonier
- **Where:** [Meeting assets: CFR MCP Winter Release (Nov 11)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881577478450865410)
- **Summary:** The conversations spike is done, but Better AI is not saving data, and Nellie will follow up with Ryan on whether it is really "done-done". Feedback goes to Aditya next sprint (Neeraj to confirm the timeline). Recognition moves from Pankaj to Ankit for time sensitivity.

### 2026-11-12 — gmail
- **Who:** Nellie LeMonier (Jira)
- **Where:** [ENG-89996 MCP | Recognition | recognition_manage_recognition](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881431467129610564) · [description update](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881579486470092016)
- **Summary:** Nellie assigned ENG-89996 to Ankit Sharma, added it to the sprint, renamed it to `recognition_manage_recognition` and rewrote the description around the MCP tool build path.

### 2026-11-12 — gmail
- **Who:** Nellie LeMonier, Neeraj Mohan (Jira)
- **Where:** [ENG-88118 MCP | Conversation Prompt | Draft my answers](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878852146740977160)
- **Summary:** Nellie asked Neeraj whether the spike ticket covers this prompt. Neeraj said he believes so, but added that things have changed since then.

### 2026-11-12 — gmail
- **Who:** Ankit Sharma (Jira)
- **Where:** [ENG-89650 Implement feedback summary generation prompt for MCP](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881625966013755501)
- **Summary:** Ankit @-mentioned Lalit to say the feedback-summary prompt may no longer be needed, given the decision to move such prompts into Agent Runtime and out of the public MCP.

### 2026-11-12 — gmail
- **Who:** Nellie LeMonier (invite) + Zoom AI summary — Nellie, Lalit, Arnav Garg, Tanveer Farooq, Ajeet Maurya, Anuj Pancholi
- **Where:** [Invite: Goals MCP Tickets](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881619292918115703) · [Meeting assets: Goals MCP Tickets (Nov 12)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881637698701112019)
- **Summary:** With Varnika out until Nov 21, Nellie took Goals MCP to Arnav and Tanveer (Early Access Dec 9, GA Jan 12). `create goal` and `update goal` will merge into one tool before Early Access to cut tool count (32 today), and the old tools are deprecated right away. Six beta customers are on test environments, and admin and utility tools will get separate MCP servers. Tanveer owes estimates and due dates for the 3 tickets plus confirmation of delivery by Dec 9/15.

### 2026-11-16 — slack
- **Who:** Ankit Sharma
- **Where:** [DM with Lalit](https://betterworks.slack.com/archives/D0B34TJAHT5/p1794816995103249)
- **Summary:** Ankit asked Lalit to confirm that deleting recognitions will not be allowed through the MCP. This is still open, and Lalit needs to answer.

### 2026-11-16 — gmail
- **Who:** Ankit Sharma (Jira)
- **Where:** [ENG-89996 MCP | Recognition | recognition_manage_recognition](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882003151842693351)
- **Summary:** Ankit pointed out that the ticket expects hashtag support, but no current tool lists the org's hashtags. He proposed a new `recognition_list_hashtags` tool and tagged Lalit, Neeraj and Nellie. Separately, he moved ENG-89996 from Draft to Ready for Refinement.

### 2026-11-16 — slack
- **Who:** Aha → Zapier bot
- **Where:** [#aha-updates](https://betterworks.slack.com/archives/C0BKR5AM9R7/p1794835003016399)
- **Summary:** The Production Date for CFRM-429 (Conversations: MCP Tools & Prompts, a customer-shared feature) was set to 2026-12-02.

### 2026-11-17 — slack
- **Who:** Cheau-Long Ng
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1794865155960459)
- **Summary:** Cheau-Long opened PRs to update the analytics LLM tools: data-api#399 and public-api-mcp#212.

### 2026-11-17 — gmail
- **Who:** Automation for Jira
- **Where:** [ENG-89357 NextGen Conversation | MCP Tools & Prompts for Conversation](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879865210523196639)
- **Summary:** ENG-89357's story points rose from 6 to 10, so the Conversations MCP scope grew. The Aha production date for the matching CFRM-429 is 2026-12-02.

### 2026-11-17 — gmail
- **Who:** Paul Agustin (Jira)
- **Where:** [ENG-88948 Feedback summary tool for MCP](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878291673571358501) · [ENG-89996 MCP | Recognition | recognition_manage_recognition](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881579486470092016)
- **Summary:** In sprint housekeeping, Paul carried ENG-88948 (now in its 4th sprint, 296–299) and ENG-89996 (298→299) over into Sprint 299.

### 2026-11-18 — slack
- **Who:** Paul Agustin
- **Where:** [#pod-meetings](https://betterworks.slack.com/archives/C035AAZ5P6H/p1794932193060479)
- **Summary:** Paul asked for code review of the stacked Meetings MCP PRs (epic ENG-89241): 7 meetings-api PRs (#460–#476) plus the public-api-mcp chain. JB and Ryan have already approved the tool design. #471 (meetings_manage_meeting_item, the only write tool) needs the closest look.

### 2026-11-18 — slack
- **Who:** Ankit Sharma
- **Where:** [DM with Lalit](https://betterworks.slack.com/archives/D0B34TJAHT5/p1794979571046829)
- **Summary:** Ankit raised hashtag handling in the recognition_manage_recognition tool (ENG-89996): the chat needs a hashtag list to add hashtags. Lalit chose to add a "List recognition hashtags" tool, despite wanting to limit the tool count, and filed it as ENG-91443.

### 2026-11-18 — slack
- **Who:** Aditya Maliyan
- **Where:** [#pod-feedback](https://betterworks.slack.com/archives/C08HR9851PS/p1795002953586929)
- **Summary:** Aditya asked for review of the Feedback MCP PRs: public-api-mcp #215 and feedback-api #824.

### 2026-11-18 — gmail
- **Who:** Aaryan Dewan (Jira)
- **Where:** [ENG-89993 NextGen Feedback | MCP Tools & Prompts for Feedback](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882186934336462049)
- **Summary:** ENG-89993 moved from Draft to In Progress. ENG-89994 (Recognition MCP tools and prompts) was re-pointed from 2 to 5 story points.

### 2026-11-18 — slack
- **Who:** Aim (Profound competitor bot)
- **Where:** [#profound-factcheck](https://betterworks.slack.com/archives/C0CJ30KAGBX/p1794938677433959)
- **Summary:** Lattice made MCP, Meetings and Auto-Updates free for all customers on 12 Nov and launched "Pace" for AI agents. That puts competitive pressure on how the MCP GA tier and pricing are positioned.

### 2026-11-19 — slack
- **Who:** Jason Zhang / Jason Bilyeu
- **Where:** [#pod-ai-chat](https://betterworks.slack.com/archives/C0BEMU079J7/p1795051259642859?thread_ts=1795021205.251509&cid=C0BEMU079J7)
- **Summary:** Agent-runtime will pass impersonator_id and impersonator_uuid from the signed gateway JWT to public-api-mcp, which passes them to core's /api/llm-tools. JZ flagged an audit risk: core should trust these headers only on impersonation-tagged tokens, or any employee could fake them.

### 2026-11-19 — slack
- **Who:** Ryan Mulready / Jason Zhang
- **Where:** [#pod-ai-chat](https://betterworks.slack.com/archives/C0BEMU079J7/p1795041453299199?thread_ts=1794946255.395089&cid=C0BEMU079J7)
- **Summary:** Ryan objected to agent-runtime copying Haven routes, prompt names and service rules. JZ agreed to use bare {kind, id} references plus MCP resource templates owned by public-api-mcp, and to close PRs #221, #222, #223 and #225. public-api-mcp still needs get-by-id templates for conversation, feedback_request and goal.

### 2026-11-19 — slack
- **Who:** Kari Yamin (early-access bot)
- **Where:** [#early-access-requests](https://betterworks.slack.com/archives/C0AS5U6HWBU/p1795029396072599)
- **Summary:** Kari asked to enable MCP Beta for the Test_Coveo org (ENG-91459), with a production request likely after testing. This is a new early-adopter customer for MCP.

### 2026-11-19 — gmail
- **Who:** Zoom AI summary (Nellie LeMonier, Tejas S)
- **Where:** [Meeting assets — AI Platform Product Acceptance](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882255995501668221)
- **Summary:** Tejas is taking over analytics, MCP and BetterAI chat. Nellie will work with Paul to remove the "submit responses" tool from the MCP GA scope and keep drafting separate from submitting. She will also have Neeraj fix the list-questions tool so it only returns questions the user is allowed to see.

### 2026-11-19 — gmail
- **Who:** Ankit Sharma / Automation for Jira
- **Where:** [ENG-91443 MCP | Recognition | recognition_list_hashtags](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882206151225053918)
- **Summary:** ENG-91443 (list hashtags tool) is now Ready for Refinement and in Sprint 299, and Ankit linked it on ENG-89996. ENG-89357 (Conversations MCP epic) went from 10 to 12 story points.

### 2026-11-20 — gmail
- **Who:** Zoom AI summary (Lalit, Paul Agustin)
- **Where:** [Meeting assets — Paul / Lalit](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882383804339849334)
- **Summary:** Paul has 5 MCP tools (down from 7) and 4 prompts built and is reworking them after review comments from Anuj, JB and Ryan. Lalit owns coordinating with Varnika to merge the create and update goal tools into one "manage goals" tool. Paul will add a "top company goals" label filter to the list-goals tool. Ownership of the recognition tools is still unclear, and coaching memory was flagged as a gap that sets competitors apart.

### 2026-11-20 — slack
- **Who:** Nellie LeMonier
- **Where:** #pod-app-platform — 2026-11-19 20:58 IST
- **Summary:** Nellie assigned ENG-90230 (MCP GA, which merges goals_create_goal and goals_update_goal into goals_manage_goal) to Victor Chen for now and asked App Platform whether they can take it in Sprint 299.

### 2026-11-20 — slack
- **Who:** Ankit Sharma
- **Where:** #pod-ai-platform — 2026-11-19 20:16 IST
- **Summary:** Ankit asked for review of the recognition-api and public-api-mcp PRs (public-api-mcp #214 and others) for ENG-89996 (manage recognition) and ENG-91443 (list hashtags).

### 2026-11-20 — gmail
- **Who:** Ankit Sharma (Jira)
- **Where:** [ENG-89996](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881579486470092016) · [ENG-91443](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882206151225053918)
- **Summary:** ENG-89996 and ENG-91443 both moved from In Progress to Code Review.

### 2026-11-20 — gmail
- **Who:** Neeraj Mohan (Jira)
- **Where:** [ENG-88118 MCP | Conversation Prompt | Draft my answers](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881554999192178443)
- **Summary:** Neeraj @-mentioned Lalit again and asked him to read the comments and close ENG-88118 if it is no longer needed. This follows a 11 Nov ask to mark it as a duplicate.

### 2026-11-20 — slack
- **Who:** Ryan Mulready / Jason Zhang
- **Where:** #pod-ai-chat — 2026-11-19 19:28 → 2026-11-20 04:28 IST
- **Summary:** Ryan and Jason agreed that MCP resource templates should declare the pages that show each record, so BetterAI chat can tell which record is open. Ryan posted POC PRs (haven #7347, public-api-mcp) and is on PTO next week. Jason will open one PR that adds `client_context.page`.

### 2026-11-23 — slack
- **Who:** Neeraj Mohan (group DM with Nellie, Lalit)
- **Where:** Group DM — 2026-11-23 15:19 IST
- **Summary:** Neeraj asked Lalit and Nellie to move the Conversation and Feedback MCP tickets into their own epics. He has already moved the tickets that sat under MCP Server GA, and wants everything grouped so the team can see what it can take on.

### 2026-11-23 — slack
- **Who:** JIRA Nudge Bot (Paul Agustin's items)
- **Where:** #meetings-nudges — 2026-11-23 09:30 IST
- **Summary:** ENG-89248 (Meetings MCP `meetings_list_meetings`) has been open 8 working days, with 4 PRs still open (meetings-api #461/#462, public-api-mcp #165/#166). ENG-89256 (Meetings MCP Phase 1 tiers and DISABLED_TOOLS) is in progress.

### 2026-11-23 — slack
- **Who:** Aaryan Dewan
- **Where:** #pod-feedback — 2026-11-23 11:13 → 13:28 IST
- **Summary:** A Feedback MCP type mismatch (`string | number` on main) caused Manish's bug. Aaryan asked for the change request to be dismissed so he can merge, and will fix the MCP spec type in his next PR.

### 2026-11-23 — gmail
- **Who:** Ankit Sharma (Jira)
- **Where:** [ENG-88948 Implement Feedback summary tool for mcp](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1878291673571358501)
- **Summary:** Ankit took Sprint 299 off ENG-88948 (Feedback summary MCP tool). It has now rolled over Sprints 296 → 298 and is not committed to the current sprint.

### 2026-11-24 — slack
- **Who:** Victor Chen
- **Where:** #pod-app-platform — 2026-11-24 02:34 / 06:41 IST
- **Summary:** Victor opened PRs for Goals MCP GA. ENG-90230 `goals_manage_goal` merges create and update (goals-api #1000, public-api-mcp #225). `goals_manage_comment` merges create and update the same way (goals-api #1001, public-api-mcp #226).

### 2026-11-24 — slack
- **Who:** Nellie LeMonier
- **Where:** #pod-app-platform — 2026-11-23 22:35 IST
- **Summary:** Nellie created ENG-91536 (MCP GA, Goals): `goals_manage_comment` replaces `goals_create_comment`. It covers create and update only this release. Delete is left out because commenters can only delete within 24 hours, and it will be added later if customers ask for it.

### 2026-11-24 — slack
- **Who:** Zendesk (Rachel Scoffield / Swaroop Kulkarni)
- **Where:** #customerfeedback — Zendesk #43943 "Betterworks API connection to Claude" — 2026-11-23 20:20 / 22:18 IST
- **Summary:** A customer wants to pilot connecting Claude to Betterworks. Support sent them the MCP Beta setup guide. This is external demand for MCP before GA.

### 2026-11-24 — slack
- **Who:** Jason Zhang
- **Where:** #pod-ai-chat — 2026-11-24 06:04 IST
- **Summary:** Jason is checking whether internal has the `bw-mcp/mcp` path for the public API MCP server. If it does, he will point agent-runtime (AI Chat) at it.

### 2026-11-25 — slack
- **Who:** Nellie LeMonier (approval)
- **Where:** #early-access-requests — 2026-11-25 03:40 IST
- **Summary:** Nellie approved ENG-91459, an MCP Beta access request for Test_Coveo. MCP Beta demand keeps coming in before GA.

### 2026-11-25 — slack
- **Who:** JIRA Nudge Bot
- **Where:** #meetings-nudges — 2026-11-25 09:30 IST
- **Summary:** Meetings MCP Phase 1 is moving: ENG-89256 (tiers / per-environment DISABLED_TOOLS) is In Progress, and ENG-89261 `meetings_list_action_items` is in Code Review (meetings-api #474 and public-api-mcp #208 are drafts, #198 is merged). Paul Agustin owns both. 24 Meetings items need attention.

### 2026-11-25 — slack
- **Who:** Aim (Profound competitive bot)
- **Where:** #profound-factcheck — 2026-11-24 23:34 IST
- **Summary:** Competitive: Leapsome is promoting AI agents plus MCP on one platform (blog dated 23 Nov), and 15Five released "15Five Agents" (18 Nov). Competitors are already marketing MCP while ours is still in Beta.

### 2026-11-26 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C0BEMU079J7/p1795625994871169?thread_ts=1795480459.663669&cid=C0BEMU079J7
- **Summary:** The latest MCP isn't deployed yet and goes to all pre-production environments next week. This answers Jason Zhang's 11-24 question about the bw-mcp/mcp path.

### 2026-11-26 — slack
- **Who:** Ankit Sharma
- **Where:** https://betterworks.slack.com/archives/C0AN2EVSU3S/p1795672308684079
- **Summary:** Ankit shared Anthropic's announcement that Skills over MCP is in public beta in Claude and that MCP Tasks is now GA.

### 2026-11-26 — slack
- **Who:** Devon Carter (CS)
- **Where:** https://betterworks.slack.com/archives/C029H8PT6CB/p1795642274341719
- **Summary:** Klaviyo ($168K ARR, renews 30 Apr 2027) is very likely not renewing because it is building an internal agentic AI layer, with a launch on Dec 7 and a regroup on Dec 9. CS wants to know whether Betterworks' AI/MCP connectivity could support Klaviyo's headless approach.

### 2026-11-26 — gmail
- **Who:** Ankit Sharma (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881579486470092016 · https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882206151225053918
- **Summary:** ENG-89996 (`recognition_manage_recognition`) and ENG-91443 (`recognition_list_hashtags`) in Sprint 299 moved back from Code Review to In Progress.

### 2026-11-27 — slack
- **Who:** JIRA Nudge Bot
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1795752050408839
- **Summary:** Meetings MCP is still stuck in review: ENG-89256 (tiers / DISABLED_TOOLS) is In Progress, and 13 items are in Code Review, almost all Paul Agustin's. These include ENG-89257 (AI provenance logging), ENG-91094 `meetings_get_meeting`, ENG-89248 `meetings_list_meetings`, ENG-90011 (OpenAPI 3 spec) and the Phase 1/2 prompts, most of them waiting 12 working days. Meetings items needing attention rose from 24 to 26.

### 2026-11-30 — slack
- **Who:** JIRA Nudge Bot
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1796011232649669
- **Summary:** Meetings MCP has not moved since 11-27. ENG-89256 (tiers / DISABLED_TOOLS) is still In Progress, and about 13 Paul Agustin items are still in Code Review after 13 working days, including ENG-89257, ENG-91094, ENG-89248, ENG-91092, ENG-89261 and ENG-90011. ENG-89251 has also been added (`meetings_manage_meeting_item`). Meetings items needing attention are steady at 26.

### 2026-11-30 — gmail
- **Who:** Automation for Jira
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882186934336462049
- **Summary:** ENG-89993 (NextGen Feedback, MCP Tools & Prompts for Feedback) went from 4 to 7 story points, so the Feedback MCP scope is growing.

### 2026-12-01 — slack
- **Who:** Emad Ahmed
- **Where:** https://betterworks.slack.com/archives/C033TEH2T/p1796121774159799?thread_ts=1796121774.159799&cid=C033TEH2T
- **Summary:** A customer won't use MCP while it is in Beta, and Emad asked when the Beta ends and whether that is Winter 2026. The BetterBrain bot found no exit date (the app is still registered as "Betterworks MCP Beta") and passed the question to Nellie. This is a GA-timing gap.

### 2026-12-01 — slack
- **Who:** Bruce Walcroft / Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C0AD587F3RA/p1796059350664999?thread_ts=1796059350.664999&cid=C0AD587F3RA
- **Summary:** The ChatGPT MCP connector on Pluto won't read goals or write them back. Nellie saw that `goals_update_goal` isn't exposed and asked Asa whether Pluto got the 4 Nov connector update along with Champagne and Orchard.

### 2026-12-01 — slack
- **Who:** Victor Chen
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1796052559784849?thread_ts=1795467876.793519&cid=C01GYVBME90
- **Summary:** A CI job failure is blocking the goals-api release to Rainforest, and Victor asked JB and Nellie to merge first. 3 PRs are still open for `goals_manage_goal` and `goals_manage_comment` (1 in goals-api, 2 in public-api-mcp).

### 2026-12-01 — slack
- **Who:** JIRA Nudge Bot
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1796097655105449
- **Summary:** Meetings items needing attention dropped from 26 to 21. Meetings MCP is still stalled: ENG-89256 has been In Progress for 14 working days, and about 13 Paul Agustin items are in Code Review, now at 14 working days.

### 2026-12-01 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881579486470092016
- **Summary:** Eden carried ENG-89996 (Recognition MCP, `recognition_manage_recognition`) into Sprint 300. This is its third sprint, after 298 and 299.

### 2026-12-01 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882206151225053918
- **Summary:** Eden carried ENG-91443 (Recognition MCP, `recognition_list_hashtags`) over into Sprint 300.

### 2026-12-04 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1796313598163349
- **Summary:** JB opened PRs to flatten the Core MCP tool responses (ENG-91165): BetterWorks #28989 and public-api-mcp #239. MCP E2E test updates follow once they're deployed.

### 2026-12-04 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1796322598911189
- **Summary:** JB opened quality-automation-services #259, which updates the MCP E2E tests for the flattened Core tools (ENG-91165).

### 2026-12-04 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1796329019415659
- **Summary:** JB opened PRs to remove the behavior instructions from the goal LLM tool descriptions (ENG-89911): goals-api #1011 and public-api-mcp #240.

### 2026-12-04 — slack
- **Who:** Ryan Mulready
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1796319776604359
- **Summary:** Ryan opened public-api-mcp #236, which links Haven data and page records to prompts. Only the conversation draft is covered so far.

### 2026-12-04 — slack
- **Who:** Ryan Mulready
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1796334457963869
- **Summary:** Ryan opened public-api-mcp #237, which links Haven pages and tools to data resources.

### 2026-12-04 — slack
- **Who:** Aditya Maliyan
- **Where:** https://betterworks.slack.com/archives/C08HR9851PS/p1796380741118409?thread_ts=1796380741.118409&cid=C08HR9851PS
- **Summary:** Aditya asked for review of feedback-api #839, which fixes rich-text handling for manage responses in the Feedback MCP. The thread has 33 replies and is still under debate.

### 2026-12-04 — slack
- **Who:** Ryan Mulready
- **Where:** https://betterworks.slack.com/archives/C08HR9851PS/p1796386801091819?thread_ts=1796380741.118409&cid=C08HR9851PS
- **Summary:** Ryan pushed back on feedback-api #839. He says MCP should not change data before returning it: if content is saved as HTML it should come back as HTML, with no special handling for lists. He also proposed updating the rich-text guidance in the creating-llm-tools-endpoints skill. This sets a cross-pod MCP output convention.

### 2026-12-04 — slack
- **Who:** JIRA Nudge Bot
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1796356829075459
- **Summary:** Meetings items needing attention went from 21 back up to 23. Meetings MCP is still stalled: ENG-89256 has been In Progress for 17 working days, and about 13 Paul Agustin MCP items are in Code Review at 14–17 working days, with several public-api-mcp PRs still drafts.

### 2026-12-04 — slack
- **Who:** Justine OConnell
- **Where:** https://betterworks.slack.com/archives/C09DP7MRB8X/p1796315354422039?thread_ts=1796315354.422039&cid=C09DP7MRB8X
- **Summary:** Marketing is planning a customer webinar on MCP in January. The main promotional push is in January, with one email going out before Christmas. This is an external commitment that depends on MCP readiness.

### 2026-12-09 — slack
- **Who:** Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C0AN2EVSU3S/p1796770736027809?thread_ts=1796770736.027809&cid=C0AN2EVSU3S
- **Summary:** Nellie and JB plan to release the latest MCP tools and prompts (core, then public MCP) to pre-prod on Wednesday 9 Dec in the afternoon. She asked the Goals, Conversations, Feedback and Recognition services to deploy to pre-prod first, because the tools won't work without them. Sudin said Feedback is already deployed and Conversations will be redeployed.

### 2026-12-09 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C0BEMU079J7/p1796753919611569?thread_ts=1796750939.374069&cid=C0BEMU079J7
- **Summary:** JB plans to cherry-pick the Core changes into release 299 for MCP pre-prod this week, then release to prod on 12/16. Cheau-Long asked for this so he can smoke-test analytics MCP in prod before his PTO, and he is out until 1/19.

### 2026-12-09 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1796763609291899?thread_ts=1796763609.291899&cid=C01GYVBME90
- **Summary:** JB opened the PR that cherry-picks the Core MCP changes to pre-prod (BetterWorks #28995, covering ENG-91221 and ENG-91165), with process overrides ENG-92300 and ENG-92302.

### 2026-12-09 — slack
- **Who:** Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C0BEMU079J7/p1796751273823589
- **Summary:** In Champagne, the MCP scopes for Conversations, Feedback, Talent and Recognition turned off by themselves after an authorization and then came back. The cause is unknown.

### 2026-12-09 — slack
- **Who:** Dori Tucker
- **Where:** https://betterworks.slack.com/archives/C0B0Q5WBN0N/p1796752356886229?thread_ts=1796752356.886229&cid=C0B0Q5WBN0N
- **Summary:** Dori reported that MCP isn't working for Pluto or Champagne in either Claude or ChatGPT, even after reconnecting.

### 2026-12-09 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C0AKJJJLPE3/p1796743107595569?thread_ts=1796743019.575449&cid=C0AKJJJLPE3
- **Summary:** The MCP Analytics Tools tests in perf-test fail every time JB re-runs them, on input-schema validation and on catalog and query-metrics errors. He flagged it to Cheau-Long.

### 2026-12-09 — slack
- **Who:** Ryan Mulready
- **Where:** https://betterworks.slack.com/archives/C0BEMU079J7/p1796763537170979
- **Summary:** Ryan opened PRs that improve logging across Haven #7553, agent-runtime #282 and public-api-mcp #248. They record which tool and which argument caused an error, without logging user data.

### 2026-12-09 — slack
- **Who:** JIRA Nudge Bot
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1796788852906209
- **Summary:** Meetings MCP is still stalled. ENG-89256 has been In Progress for 20 working days, and 13 Paul Agustin MCP stories have sat in Code Review for 17–20 working days, with most public-api-mcp PRs still drafts.

### 2026-12-09 — gmail
- **Who:** Zoom AI summary (Cross team sync on AI Chat, 8 Dec)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884036121673243558
- **Summary:** MCP goes to pre-prod first and to prod after next Tuesday's deploy, and meetings may not make GA. Customers will be steered to the BW-MCP route for GA. Cheau-Long's analytics engine is ready to test behind a secret flag for 5–20 beta customers, including Sony Interactive. Impersonation write tools are on hold until the auth gaps are documented.

### 2026-12-09 — gmail
- **Who:** Zoom AI summary (App Platform QA & Product Acceptance, 9 Dec)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884074972305569878
- **Summary:** MCP goes to pre-prod this afternoon. Three MCP platform-board tickets still need Abhishek's QA: a schema-output change (including the edge case of fiscal-calendar names with semicolons), removing "beta" from the authorization screen, and a pen-test fix for origin headers.

### 2026-12-09 — gmail
- **Who:** Zoom AI summary (Lalit / Nellie 1:1, 8 Dec)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884071690178166044
- **Summary:** After Nellie's roadmap review with Jay-Z, AI-module MCP tools move to the spring release and an internal (non-public) MCP will serve BetterAI. Existing GenAI features will move to their individual pods (Talent, Goals, Meetings), and Nellie and Lalit will partner on that transition in spring.

### 2026-12-09 — gmail
- **Who:** Automation for Jira
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1876553198002044755
- **Summary:** ENG-88105 (AI Modules – MCP Tools & Prompts) grew from 17 to 19 points. It has kept growing since September, when it started at 3.

### 2026-12-10 — slack
- **Who:** Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C0298HV20/p1796857837721259
- **Summary:** Nellie announced in #general that MCP v0.167.0 is live on Champagne, with GA to production targeted for next week. It adds write tools (goals, goal comments, recognition, conversation and feedback drafts), analytics read tools for admins, the draft_conversation_responses prompt and a new /services/bw-mcp/mcp route (the old mcp-beta route still works). Feedback goes to #champagne-mcp-support, and BetterAI is the preferred test client.

### 2026-12-10 — slack
- **Who:** Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C0BEMU079J7/p1796867050723289?thread_ts=1796867050.723289&cid=C0BEMU079J7
- **Summary:** In a Rainforest test of the Draft Conversation Responses prompt, Claude completed every evidence lookup first try, while BetterAI missed sources such as peer feedback and took 171 s. Nellie filed four fixes: ENG-92386 (agent runtime, Jason Zhang), ENG-92392 (prompt), ENG-92393 (goals tool argument examples as JSON, maybe JB) and ENG-92394 (analytics metric guidance, Cheau-Long).

### 2026-12-10 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C43EBBLCV/p1796845650573599?thread_ts=1796845650.573599&cid=C43EBBLCV
- **Summary:** JB requested approval to deploy Core v1.299.1 and MCP (public-api-mcp #249) to pre-production only, under overrides ENG-92300 and ENG-92302 and ops ticket OPS-3903. Nellie later confirmed in #pod-ai-chat that the latest MCP is in pre-prod.

### 2026-12-10 — slack
- **Who:** Jason Zhang
- **Where:** https://betterworks.slack.com/archives/C0BEMU079J7/p1796855588458419
- **Summary:** Jay-Z deployed the latest agent-runtime to Pluto, Champagne and Orchard using the new bw-mcp path, with impersonation and page context turned on.

### 2026-12-10 — slack
- **Who:** Taylor Choi / Nellie LeMonier (early-access bot)
- **Where:** https://betterworks.slack.com/archives/C0AS5U6HWBU/p1796858101209499
- **Summary:** Nellie approved early access ENG-92372 for Outfront to join the MCP Beta, because they want to test MCP with Copilot.

### 2026-12-10 — gmail
- **Who:** Zoom AI summary (App Platform Daily Standup, 9 Dec)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884116936535535547
- **Summary:** JB thinks the ChatGPT MCP integration may be failing because the tool list exceeds a 5,000-token limit, which could force a tool restructure. He is confirming this with Ryan. A list-delimiter (semicolon/pipe) spike is deferred until after the winter release so it doesn't affect GA.

### 2026-12-11 — slack
- **Who:** Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C0B0Q5WBN0N/p1796935549307969?thread_ts=1796926501.607749&cid=C0B0Q5WBN0N
- **Summary:** Nellie found the root cause of goal creates failing on Champagne. MCP v0.167.0, which has goals_manage_goal (ENG-90230), went to Champagne/Pluto/Orchard, but goals-api there is still v1.582.0 and lacks /llm-tools/goals/manage. The result is 26 calls from 4 users, all 404. Rainforest (goals-api v1.595) works, with 411 creates. Promoting MCP must ship goals-api v1.595 or later with it. She also cross-posted to #eng-mcp.

### 2026-12-11 — slack
- **Who:** Nellie LeMonier, Victor Chen
- **Where:** https://betterworks.slack.com/archives/CTEDNQQLS/p1796935983742409?thread_ts=1796935983.742409&cid=CTEDNQQLS
- **Summary:** Nellie asked for a goals-api deploy to Champagne, Pluto and Orchard. After JB deployed, Victor confirmed that goals_manage_goal and goals_manage_comment now work.

### 2026-12-11 — slack
- **Who:** Jason Bilyeu, Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/CTEDNQQLS/p1796950631891289?thread_ts=1796935983.742409&cid=CTEDNQQLS
- **Summary:** goals-api v1.596.0 goes to prod for P1 ENG-92196. Until the public MCP prod release next Wednesday, goals_create_goal, update_goal and create_comment will 404 on prod MCP (v0.81.0). Nellie accepted this as a known issue: in the last 30 days only Ingenio used those tools, and not since 1 Dec. Reads are unaffected.

### 2026-12-11 — slack
- **Who:** Ryan Mulready
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1796932867052779
- **Summary:** Ryan asked for review of public-api-mcp #252, which adds more logging for unauthorized MCP requests.

### 2026-12-11 — slack
- **Who:** Cristina Madrigal
- **Where:** https://betterworks.slack.com/archives/C033TEH2T/p1796936972095969?thread_ts=1796936972.095969&cid=C033TEH2T
- **Summary:** SIE wants a year-by-year ratings distribution by leader and region in one view, and asked whether it will be available through MCP. BetterBrain found no source confirming MCP access to Insights visuals, so this is customer demand for analytics tools in MCP.

### 2026-12-15 — slack
- **Who:** Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/CELP1R10D/p1797341328096879
- **Summary:** Nellie asked the Conversations team for the status of their pending MCP work. MCP is going to pre-prod again today and to production tomorrow (16 Dec), and she needs to know whether that work can be included.

### 2026-12-15 — slack
- **Who:** Maher Hanafi
- **Where:** https://betterworks.slack.com/archives/C04KBSK65/p1797267211267899
- **Summary:** All Claude Beta MCPs were decommissioned. Users must reconnect to the BetterWorks Pluto MCP server (sales) or BetterWorks Champagne (#champagne-mcp-support); the restricted MCP set is now live (#general).

### 2026-12-15 — slack
- **Who:** Cristina Madrigal / Nellie LeMonier
- **Where:** https://betterworks.slack.com/archives/C033TEH2T/p1797287818254299?thread_ts=1797287818.254299&cid=C033TEH2T
- **Summary:** SIE asked how to tell whether MCP is connected to their test or production instance. Nellie said users in both orgs must disconnect, switch to the production org, reconnect and run "who am I". BetterBrain noted no field labels the environment, so they should compare `org_uuid`.

### 2026-12-15 — slack
- **Who:** Jason Bilyeu
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1797282247444189
- **Summary:** JB opened public-api-mcp #258 (plus E2E tests) for ENG-92586, a fix for legacy-protocol sessions across instances. He believes this has caused sporadic failed tool calls and early forced reconnects in production.

### 2026-12-15 — slack
- **Who:** Hung Truong / Cheau-Long Ng
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1797290510544219
- **Summary:** Hung opened goals-api #1019 and public-api-mcp #260 for ENG-92393, so goals-tool argument examples are JSON rather than query strings. Cheau-Long opened public-api-mcp #259 to improve analytics-tool accuracy with Gemma.

### 2026-12-15 — slack
- **Who:** Sudin Maharjan
- **Where:** https://betterworks.slack.com/archives/C43EBBLCV/p1797283390693969
- **Summary:** Conversation service v0.650.0 shipped to pre-prod and prod, including ENG-91991, which fixes the conversations_list_questions MCP tool so it returns participant information.

### 2026-12-15 — slack
- **Who:** JIRA Nudge Bot (#meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1797307229970439
- **Summary:** Meetings MCP has 23 items needing attention. ENG-89256 (Phase 1 tiers and per-environment DISABLED_TOOLS) is in progress, and the 1:1-prep and week-prep prompts (ENG-89253/89254) are still open PRs after 24 working days.

### 2026-12-17 — slack
- **Who:** Jason Bilyeu
- **Where:** #pod-app-platform (Slack, 2026-12-17 21:14 IST)
- **Summary:** JB opened BetterWorks PR #29015 to isolate MCP tokens from web tokens and allow multiple MCP tokens with unique scopes.

### 2026-12-17 — slack
- **Who:** Zendesk
- **Where:** #customerfeedback (Slack, 2026-12-17 19:04 IST)
- **Summary:** The support article draft for Betterworks MCP Server (NextGen) is waiting for review; Aha shows Connected Intelligence MCP GA as Shipped on 2026-12-17.

### 2026-12-18 — slack
- **Who:** JIRA Nudge Bot
- **Where:** #meetings-nudges (Slack, 2026-12-18 09:30 IST)
- **Summary:** Meetings board has 14 items needing attention; ENG-89256 (Meetings MCP Phase 1 tiers and DISABLED_TOOLS) is still in progress.

### 2026-12-21 — gmail
- **Who:** Sweta Kande (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882186934336462049
- **Summary:** ENG-89993 (NextGen Feedback MCP tools and prompts for Feedback) was marked Done on 12-21.

### 2026-12-21 — slack
- **Who:** JIRA Nudge Bot
- **Where:** #meetings-nudges (Slack, 2026-12-21 09:30 IST)
- **Summary:** Meetings board has 15 items needing attention; ENG-89256 (Meetings MCP Phase 1 tiers and DISABLED_TOOLS) is still in progress with Paul Agustin.

### 2026-12-22 — slack
- **Who:** JIRA Nudge Bot
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1797912031971139
- **Summary:** #meetings-nudges: 18 items need attention; ENG-89256 still in progress (29 working days, Paul Agustin); several Meetings MCP tools/prompts in Code Review (ENG-91292, 89253, 89254, 91092, 89261, 89251, 91094).

### 2026-12-22 — slack
- **Who:** Abhishek Punj
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1797866529135689
- **Summary:** Moved ENG-92393 (MCP Goals tools: argument examples as JSON) to PA.

### 2026-12-22 — slack
- **Who:** Zendesk tracker
- **Where:** https://betterworks.slack.com/archives/C03QDA82H/p1797861568700429
- **Summary:** Zendesk ticket #44216 (MCP support article) solved and added to tracker.

### 2026-12-22 — gmail
- **Who:** Jira
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1879865210523196639
- **Summary:** ENG-89357 (Conversation MCP Tools & Prompts epic) story points changed from 20 to 23.

### 2026-12-23 — slack
- **Who:** #meetings-nudges bot
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1797998458974639
- **Summary:** 18 items; ENG-89256 still in progress (30 working days, Paul Agustin); 7 Meetings MCP items in Code Review (ENG-91292, 89253, 89254, 91092, 89261, 89251, 91094).

### 2026-12-23 — slack
- **Who:** Sudin Maharjan
- **Where:** https://betterworks.slack.com/archives/C43EBBLCV/p1797977075577359
- **Summary:** Conversation service v0.668.0 deployed, including ENG-92863 MCP reliability fixes (consistent state enum handling, better draft-save errors).

### 2026-12-23 — slack
- **Who:** Victor Chen
- **Where:** https://betterworks.slack.com/archives/C01GYVBME90/p1797953127158949?thread_ts=1797455857.281289&cid=C01GYVBME90
- **Summary:** ENG-92826: MCP reads APIs that still return name and email in Winter; hiding email in APIs in Spring will need a stable identifier.

### 2026-12-23 — gmail
- **Who:** Nellie LeMonier (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885298057888643045
- **Summary:** ENG-88115 (MCP Goals draft_my_goals prompt) parent changed ENG-88105 → ENG-92895 (12-22).

### 2026-12-23 — gmail
- **Who:** Nellie LeMonier (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885298038276343256
- **Summary:** ENG-88114 (MCP goals_suggest_goals) parent changed ENG-88105 → ENG-92895 (12-22).

### 2026-12-23 — gmail
- **Who:** Zoom (App Platform QA & Product Acceptance summary, 12-23)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885342401539104102
- **Summary:** Sanchit Kanwar to try to finish testing the MCP tickets (needed for the Better AI Slack feature), desk-lift and Martha's tickets before the break.

### 2026-12-24 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798084844713389
- **Summary:** ENG-89256 still In Progress (31 working days, Paul Agustin); 7 Meetings MCP items in Code Review (ENG-91292, 89253, 89254, 91092, 89261, 89251, 91094); ENG-89259, 89248, 89257, 90011 in Product Acceptance.

### 2026-12-25 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798171218714619
- **Summary:** Meetings MCP: ENG-89256 still In Progress (32 working days, Paul Agustin); 7 items still in Code Review (ENG-91292, 89253, 89254, 91092, 89261, 89251, 91094); ENG-89259, 89248, 89257, 90011 still in Product Acceptance.

### 2026-12-28 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798430449326219
- **Summary:** Meetings MCP: ENG-89256 still In Progress (33 working days, Paul Agustin); 7 items still in Code Review (ENG-91292, 89253, 89254, 91092, 89261, 89251, 91094); ENG-89259, 89248, 89257, 90011 still in Product Acceptance.

### 2026-12-29 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798516829242809
- **Summary:** Meetings MCP: ENG-89256 still In Progress (34 working days, Paul Agustin); 7 items still in Code Review (ENG-91292, 89253, 89254, 91092, 89261, 89251, 91094); ENG-89259, 89248, 89257, 90011 still in Product Acceptance.

### 2026-12-29 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881579486470092016
- **Summary:** ENG-89996 (MCP recognition_manage_recognition) rolled over into Sprint 302 after Sprints 298–301.

### 2026-12-29 — gmail
- **Who:** Eden Owen (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1882206151225053918
- **Summary:** ENG-91443 (MCP recognition_list_hashtags) rolled over into Sprint 302 after Sprints 299–301.

### 2026-12-30 — slack
- **Who:** Akhil Desai
- **Where:** https://betterworks.slack.com/archives/CELP1R10D/p1798562636028509
- **Summary:** P1 ENG-92981 (NYU Langone: new managers saw blank review answers after a manager change); initial analysis tied it to policy tightening done for the MCP leakage; fix released and verified for the impacted user on 30 Dec.

### 2026-12-30 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798603212049959
- **Summary:** ENG-89256 still In Progress (35 working days, Paul Agustin); Code Review includes ENG-91092/89253/89251/89261/89254/91094/91292; Product Acceptance includes ENG-90011/89259/89257/89248.

### 2026-12-31 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798689642631119
- **Summary:** Meetings MCP: ENG-89256 still In Progress (36wd, Paul Agustin); Code Review includes ENG-91092/89253/89251/89261/89254/91094/91292; Product Acceptance includes ENG-90011/89259/89257/89248.

### 2027-01-01 — slack
- **Who:** JIRA Nudge Bot (meetings-nudges)
- **Where:** https://betterworks.slack.com/archives/C0CB72D60Q2/p1798776020333309
- **Summary:** Meetings MCP: ENG-89256 still In Progress (37wd, Paul Agustin); Code Review includes ENG-91092/89253/89251/89261/89254/91094/91292; Product Acceptance includes ENG-90011/89259/89257/89248.

### 2027-01-01 — slack
- **Who:** Sriram CS
- **Where:** https://betterworks.slack.com/archives/G012YC7KJG7/p1798763400134559
- **Summary:** New Year note to #betterworks_india lists MCP tools among the marquee features delivered in 2026 (no new decision or action).
