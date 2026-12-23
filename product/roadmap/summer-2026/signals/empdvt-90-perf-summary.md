# EMPDVT-90 / ENG-73594 — Performance Summary Redesign

**Aha:** `EMPDVT-90` · **Jira:** ENG-73594 (Dev Complete, 7 mostly-Done sprint items)
**Owner:** Nellie (sponsor)
**Composite score:** 9 (P0 finish — ship-by-default)
**Bucket:** P0 (finish)

## Signals

### 2026-05-25 — slack
- **Who:** Aakansha Srivastava
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1779695870007809)
- **Summary:** PR review request for ENG-81013 (Performance Summary jsondecode fix), with branch deployed to Rainforest for testing; tagging Riya Malik and Tejas for review.

### 2026-05-25 — slack
- **Who:** Aakansha Srivastava
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1779716323006229)
- **Summary:** Follow-up PR review request for ENG-81013 (Performance Summary jsondecode fix) — QA now complete on Rainforest; PR#529 ready for team review.

### 2026-05-29 — slack
- **Who:** Riya Malik
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1780042289931109)
- **Summary:** Performance Summary correctly picks up scheduled conversation data; anytime conversations have a bug in the Conversations module (team investigating); Riya will re-verify Performance Summary integration once Conversations bug is resolved.

### 2026-06-01 — slack
- **Who:** AIOnCallBot (on-call alert)
- **Where:** [#internal-ai-alerts](https://betterworks.slack.com/archives/C0B26A0EC5U/p1780304105700659)
- **Summary:** CRITICAL alert on ai-pluto-errors: performance_summary feature failing — LLM returned unparseable JSON or upstream schema changed; dependency team flagged to investigate LLM proxy schema changes; Aakansha Srivastava on-call.

### 2026-06-02 — slack
- **Who:** Hemant Kumar
- **Where:** [DM — Lalit Maharana](https://betterworks.slack.com/archives/D0B1J102F34/p1780384501046599)
- **Summary:** Hemant flagged ENG-74804 to Lalit — design question on performance summary fiscal year rollover; Nellie clarified the current behavior (summaries stay in the configured FY until admin rolls it over) is expected; Hemant asking whether to close the ticket and proposed adding an admin warning for past-end-date FY configs.

### 2026-06-03 — slack
- **Who:** Tejas S
- **Where:** [Group DM (Tejas S, Nellie LeMonier, Lalit Maharana)](https://betterworks.slack.com/archives/C0B1Y367FK3/p1780457400484669)
- **Summary:** Tejas asked for feature flag rollout date for Performance Summary UI redesign — needs timeline to prioritize updating AI E2E automated test suite before new design goes live.

### 2026-06-05 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19e939793d054869 — "Meeting assets for Nellie / Lalit - Roadmap priorities are ready!"
- **Summary:** Nellie flagged a new story on performance summary bucketing by fiscal year; she will refine the story and discuss with Jay-Z (Jason Zhang) about potential impacts on search and filter capabilities.

### 2026-06-10 — slack
- **Who:** Joe Tambascio
- **Where:** [#oppty-gtm](https://betterworks.slack.com/archives/C0B7ZS5EJMU/p1781044959708169)
- **Summary:** Customer surfaced in GTM channel needs dual competency ratings (current-role performance + promotion-readiness) in one system to replace Excel tracking — adjacent scope signal for Performance Summary redesign.

### 2026-06-11 — slack
- **Who:** Tejas S
- **Where:** [#pluto_support](https://betterworks.slack.com/archives/C02CYPAHR4Y/p1781147026358339)
- **Summary:** Data cleanup confirmed complete in Pluto database — performance_summary orphan records cleared (0 remaining as of 2026-06-11T03:02:33 UTC).

### 2026-06-11 — slack
- **Who:** Riya Malik
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1781176306740979)
- **Summary:** QA testing complete for Conversation Writing Assistant (CWA) and Feedback Writing Assistant (FWA) on gemma model integration across Haven and Legacy — 100 tests, 100% pass rate, overall quality 9.0/10 (grammar 9.1, formatting 9.2); performance_review conversation category 100% pass — adjacent AI quality signal for the platform pod.

### 2026-06-15 — slack
- **Who:** Amy Culverhouse
- **Where:** [#oppty_drreddy](https://betterworks.slack.com/archives/C0BA636686B/p1781524666841779)
- **Summary:** Dr. Reddy's (active evaluation, FY27 go-live target) surfaced explicit need for AI-driven performance management including goal recommendations, manager insights, and AI support for performance workflows — external prospect validation that performance summary + AI direction is market-relevant.

### 2026-06-26 — slack
- **Who:** Riya Malik
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1782447934208549)
- **Summary:** Production incident: Performance Summary returning 500 errors (14 replies in thread, Tejas cc'd) — possible regression or infra issue requiring active investigation.

### 2026-07-07 — slack
- **Who:** Support incident bot
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1783430495483989)
- **Summary:** P2 support incident filed: ENG-84564 — Teacher Retirement System of Texas reporting AI Performance Summary still showing last fiscal year's data under YTD; customer-facing data staleness bug.

### 2026-07-07 — slack
- **Who:** Rachel Scoffield
- **Where:** [#product](https://betterworks.slack.com/archives/C033TEH2T/p1783430541866319)
- **Summary:** Rachel raised Jira ENG-84564 after confirming the issue is not matching what Nellie described — P2 customer incident on AI Performance Summary showing stale FY data for an org that has reached out.

### 2026-07-08 — slack
- **Who:** Aakansha Srivastava
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1783487894025249)
- **Summary:** Follow-up on ENG-84564 (Teacher Retirement System of Texas): confirmed prod customer-facing issue; fix is to regenerate performance summary for the affected org; Tejas and Bhavesh Vaviya looped in for execution.

### 2026-07-09 — slack
- **Who:** n8n-e2e-notifier (bot)
- **Where:** [#nextgen-haven-tests](https://betterworks.slack.com/archives/C09JQFLK5D1/p1783585809007119)
- **Summary:** E2E test failures detected on commit "chore(ENG-80935): Gemma 4 implementation for Performance Summary (#6398)"; integration pod (Harikrishnan S), feedback pod (Manish Tomar), and AI pod (Tejas S, Riya Malik) all tagged for investigation.

### 2026-07-09 — slack
- **Who:** Paul Agustin
- **Where:** [#product](https://betterworks.slack.com/archives/C033TEH2T/p1783597620191659)
- **Summary:** Brief mention in a product discussion thread: "Don't we include it in the AI Performance Summary" — signals Performance Summary scope is surfacing in broader product conversations.

### 2026-07-09 — Tokenizer fix confirmed; Teacher Retirement fix still blocked on 11.5-day DAG; fiscal-year-filter UX approved (zoom)
**Source:** Zoom — "AI Platform Product Acceptance" 2026-07-09 (UUID 85644A0C-818C-4E67-85E8-EF2383CC16E6)
**Type:** risk
**Owner-impact:** Tejas, Nellie, Bhavesh, Akansha, Imad

Product-acceptance review confirmed the tokenizer fix for Gemma + Feedback Summary integration is resolved (output token count now logged), and closed out embedding/norm-API decoupling and internal cluster-service URL migration (both verified on Rainforest, released/monitoring on Pluto). On the open Teacher Retirement System of Texas incident (ENG-84564): the pre-processing re-trigger from 7/7 is still pending completion of the long-running DAG (~11.5 days) before the fix (regenerate + cache new data) can land; Akansha/Bhavesh continuing investigation on the related US-East/EU preprocessing-timing bug. Separately, Nellie presented fiscal-year-filter UX options (banner/dropdown to flag stale-FY display with a switch-to-current-year action) which Tejas approved; the same fix is slated for Feedback Summary since it shares the same underlying logic.

**Implication for ranking:** confirms the Teacher Retirement fix is still blocked on DAG completion, not yet resolved despite the 7/8 "fix in progress" entry — worth flagging to Nellie if it's not closed out by early next week.

### 2026-07-20 — slack
- **Who:** Tejas S
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT)
- **Summary:** Tejas planned to deploy the ENG-84826 branch (performance summary incorrectly attributing a conversation to manager rather than direct reports) to llm-engine on Rainforest for testing by 2PM; flagged to Riya Malik in case it blocked her Rainforest testing.

### 2026-07-20 — gmail
- **Who:** Nellie LeMonier (→ lalit.maharana@betterworks.com, bhavesh.vaviya@betterworks.com)
- **Where:** Email thread 19f7e51a6228f40e — "Updated invitation: Sync on Pre-processing Performance & Feedback Summaries @ Mon Jul 20, 2026 10:30pm – 11pm (IST)"
- **Summary:** Nellie invited Lalit and Bhavesh to align on what can be delivered for the summer release on pre-processing improvements for Performance and Feedback Summaries.

### 2026-07-20 — Automatic year-rollover still broken in production for at least two customers; added manual/automatic controls, planning added friction before auto-close (zoom)
**Source:** Zoom — "Lalit / Nellie 1:1" 2026-07-20 (UUID B6EF1C50-F3E9-4118-92BC-BCCC98B81B35)
**Type:** risk
**Owner-impact:** Nellie, Bhavesh

Nellie flagged that AI pre-processing/performance-summary rollover doesn't yet reliably auto-detect when the current year ends and transition data — she's added both automatic and manual year-closure controls, but the automatic path is not switching over correctly and two customers have already reported the issue in production. She's working with Bhavesh to find and fix the broken pre-processing spots. Lalit and Nellie agreed to add friction before any system closure — a notification ahead of automatic rollover so users can switch to manual mode if needed.

**Implication for ranking:** Two live customer-reported failures on automatic rollover — worth confirming this is captured as a bug (not just the fiscal-year-filter UX item already tracked 2026-07-09) and prioritized against the Mon 7/20 pre-processing sync with Bhavesh.

### 2026-07-21 — slack
- **Who:** Tejas S
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1784626520743899)
- **Summary:** Performance summary fix for incorrectly attributing manager conversation data is in; Nellie suggested keeping it in the internal environment for monitoring before broader rollout.

### 2026-07-22 — gmail
- **Who:** Zoom (no-reply@zoom.us → lalit.maharana@betterworks.com)
- **Where:** Email thread 19f85b546c8b13fe — "Meeting assets for Sync on Pre-processing Performance & Feedback Summaries are ready!"
- **Summary:** Zoom delivered meeting summary for a sync on pre-processing performance & feedback summaries; meeting focused on refining tickets and planning.

### 2026-07-27 — slack
- **Who:** Aakansha Srivastava
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785137183546879)
- **Summary:** Aakansha pinged the team for code reviews on 3 pending PRs in llm-engine: Performance Summary (PR#567), Skills (PR#563), and meetings summary (PR#557) — all still awaiting review.

### 2026-07-21 — Word-limit retries dropped for accuracy+user notice; fiscal-year auto/manual rollover UI planned; new ticket to fix conversations-API filter bug feeding bad Perf Summary + Goal Assist data (zoom)
**Source:** Zoom — "Sync on Pre-processing Performance & Feedback Summaries" 2026-07-21 (UUID 70A6DFDA-2186-4B31-BB98-E68BCB02E5EB)
**Type:** scope-decision
**Owner-impact:** Nellie, Bhavesh, Tejas, Jason Zhang, Lalit

Bhavesh clarified the over-word-limit ticket doesn't need retries — instead pre-processing will improve accuracy up to 50% over the limit and notify the user when input is too large; Lalit owns the notification wording/AC, Bhavesh owns implementation. Nellie confirmed one-on-one pre-processing/summary stays available while admin settings are off, but "prep recap" and other new pre-processing features are postponed to winter. On fiscal-year handling, Nellie proposed automatic FY conversion for data buckets with an optional manual-override/close control, scoped only to the features that implement it (not platform-wide); Bhavesh will investigate the current pre-processing FY implementation and report back. Tejas identified a conversations-API bug where owner-ID/peer-ID filters pull incorrect manager-reportee data into Performance Summary and Goal Assist — the team agreed to a new ticket to delete affected prior-FY records and let pre-processing repopulate correct data, with Tejas and Bhavesh syncing on the approach the next day. Nellie will also write up user stories for FY-transition/date-range-filter changes and is considering dropping skill filters in favor of a pre-processed ~180-day bucket for date-range search.

**Implication for ranking:** Directly extends the 2026-07-20 automatic-rollover risk entry above — the pre-processing fix approach (delete + repopulate) and FY architecture are now scoped, and the conversations-API filter bug is a *new*, previously-uncaptured defect feeding bad Perf Summary/Goal Assist data that should get its own tracked ticket.

### 2026-07-28 — slack
- **Who:** Bhavesh Vaviya
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785233297379679)
- **Summary:** Asked Riya Malik and Tejas S to test two live fiscal-year issues on Rainforest: ENG-85150 (NYU Langone — AI Summaries not displaying for current and previous FY) and ENG-84564 (Teacher Retirement System of Texas — AI Performance Summary still showing last FY data under YTD); expected behavior defined by Nellie in the ticket comments.

### 2026-07-28 — slack
- **Who:** Tejas S
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785222300569699)
- **Summary:** Confirmed performance summary fix is available on Champagne and suggested asking Tyler (customer contact) to verify the fix resolves the reported issue.

### 2026-07-28 — slack
- **Who:** Riya Malik
- **Where:** [#pod-ai-quality](https://betterworks.slack.com/archives/C0B8QJE1BM2/p1785213732628119)
- **Summary:** Deleted orphan performance summary records in the Rainforest environment — environment cleanup ahead of fiscal-year rollover testing.

### 2026-07-30 — slack
- **Who:** Riya Malik
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1785401245267489)
- **Summary:** Raised PR for ENG-85469 (Update AI Performance Summary E2E tests to handle short and long summaries) — PR #6527 in haven repo; tagging Tejas S for review.

### 2026-08-06 — slack
- **Who:** Michelle Wu (request) / Eden Owen (approval)
- **Where:** [#early-access-requests](https://betterworks.slack.com/archives/C0AS5U6HWBU/p1785958836443889)
- **Summary:** Crowe (Org #1449) early access to NextGen Print Performance Snapshot (ENG-85785, EMPDVT-133) approved for production — customer has been waiting since their March 7, 2026 upgrade; adjacent signal to EMPDVT-90.

### 2026-08-11 — slack
- **Who:** BetterBrain (bot, citing Product confirmation)
- **Where:** [#product](https://betterworks.slack.com/archives/C033TEH2T/p1786454898706709)
- **Summary:** BetterBrain confirmed that "Areas for Development" bullets in the AI Performance Summary are generated per-profile (not static onboarding copy), and the generator runs even when modules such as Feedback are disabled in the org — open question remains on whether wording adapts to the org's Goals-vs-OKR terminology setting; Nellie LeMonier tagged for verification.

### 2026-08-26 — slack
- **Who:** Aha! (Zapier bot)
- **Where:** [#aha-updates](https://betterworks.slack.com/archives/C0BKR5AM9R7/p1787722802793009)
- **Summary:** AI-219 (Improve Date Range Filters: AI Performance Summary, Feedback Summary and Skills Phase 3 pre-processing) production date slipped from 2026-09-30 to 2027-01-12 — adjacent roadmap item, signals further delay on summary date-range enhancements.

### 2026-08-26 — slack
- **Who:** JIRA Nudge Bot (release deploy)
- **Where:** [#eng-releasemgmt](https://betterworks.slack.com/archives/C43EBBLCV/p1787711738227019)
- **Summary:** ENG-84564 (AI Performance Summary showing last FY YTD data — Teacher Retirement System of Texas) shipped to production in v1.291.2.

### 2026-09-01 — gmail
- **Who:** Zoom (meeting invite; attendee: Lalit)
- **Where:** Zoom meeting email (thread 1a0584446fd71e9c) — "Meeting assets for Fiscal year filters for Performance Summary and Feedback Summary are ready!"
- **Summary:** Meeting (pre-2026-09-01) covered fiscal year filter requirements for Performance Summary and Feedback Summary — likely scoping follow-on work to date-range filtering (adjacent to AI-219 slip flagged 2026-08-26).

### 2026-09-17 — gmail
- **Who:** Zoom (meeting assets notification; attendee: Lalit)
- **Where:** Zoom meeting email (thread 1a0adbcb216f2bfa) — "Meeting assets for AI Platform - Refinement are ready!"
- **Summary:** AI Platform Refinement meeting (00:42:55 duration) recording available; email body matched "performance summary" search — likely covered EMPDVT-90 ship-readiness or related summary topics during the refinement session.

### 2026-10-22 — slack
- **Who:** Maher Hanafi, Jason Zhang, Holly Wenneson
- **Where:** #tmp-amc-issues — 2026-10-22 02:53–03:15 IST
- **Summary:** Urgent AMC escalation ENG-89648: AI Performance Summary generated by SuperAdmin omits Conversations data (Conversations API filters before permission policy applies); Maher asked why it wasn't handed to the Conversations pod. Manager and user summaries are unaffected.

### 2026-10-22 — slack
- **Who:** Neeraj Mohan (via #bot-eng-support-incidents)
- **Where:** #bot-eng-support-incidents — 2026-10-22 10:28 IST
- **Summary:** ENG-89648 moved Unreviewed → In Review, assignee Tejas S.

### 2026-10-23 — slack
- **Who:** Nellie LeMonier
- **Where:** #pod-ai-platform — 2026-10-23 05:57 IST
- **Summary:** Created ENG-89981 (Super Admin gets no Conversations data in AI Performance Summary — llm-engine conversations query) as the fix for the AMC escalation; asked Bhavesh or Ankit to pick it up.

### 2026-10-23 — slack
- **Who:** Ankit Sharma
- **Where:** #pod-ai-platform — 2026-10-23 19:09 IST
- **Summary:** Open question to Nellie: should confidential conversation answers be included in AI Performance Summary, and for which viewers (employee, manager, Super Admin/HR Admin)?

### 2026-10-23 — slack
- **Who:** Amanda Iles
- **Where:** #tmp-amc-issues — 2026-10-23 01:14 IST
- **Summary:** AMC call prep: 8 support incidents since AMC's Sept 18 NextGen upgrade (7 Done, 1 In Review), including the Performance Summary/Conversations escalation.

### 2026-10-26 — slack
- **Who:** Ankit Sharma
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1793016592092989?thread_ts=1792704838.933389&cid=C04N1P7N1PT)
- **Summary:** ENG-89981 fix (adding filter[user_id]) solves Super Admin case but would make AI Performance Summary error (404 → llm-engine failure) for new managers in orgs hiding past-manager conversations; asking Sudin Maharjan whether listing vs. requester permission check mismatch is intended.

### 2026-10-27 — gmail
- **Who:** Jason Zhang
- **Where:** [Invitation: Performance Summary MCP tools Discussion](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880177822946551676)
- **Summary:** Performance Summary MCP tools discussion held Oct 27 10:30–11:15 IST with Aakansha, Ankit, Hemant, Okan (cc Lalit, Cheau, Sagar, Nellie) — Perf Summary is being scoped as an MCP-exposed service.

### 2026-10-28 — slack
- **Who:** Nellie LeMonier
- **Where:** #pod-ai-platform — 2026-10-28 09:29 IST
- **Summary:** Proposed excluding confidential responses entirely from AI Performance Summary to avoid leaks (data stays in the API), asked Neeraj for input.

### 2026-10-28 — gmail
- **Who:** Ankit Sharma (Jira mention)
- **Where:** [ENG-90145 AI Performance Summary cache serves one viewer's summary to another viewer](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880275235472848319)
- **Summary:** New bug ENG-90145: Perf Summary cache can serve one viewer's summary to another, so confidential answers can leak; Lalit mentioned.

### 2026-10-28 — slack
- **Who:** Zendesk (Holly Wenneson, AMC Theatres)
- **Where:** #customerfeedback — 2026-10-27 22:48 IST (ticket 43471)
- **Summary:** AMC Theatres super-admin visibility issue: Conversations not pulling into Performance Summary; root cause found, fix timeline pending.

### 2026-10-28 — slack
- **Who:** Tejas S
- **Where:** Group DM (Jason Zhang, Tejas, Maher Hanafi, Nellie, Lalit) — 2026-10-28 16:27 IST
- **Summary:** Shared Sept token-usage breakdown for rainforest + prod; TEXT_SUMMARISER (feedback/perf summary, goal assist) is the shared prompt; MEETING_INSIGHTS and PDP_COURSE_RECOMMENDATIONS show no prod rows.

### 2026-10-29 — gmail
- **Who:** Lalit, Nellie, Ankit Sharma, Jason Zhang, Sagar, Tejas (Zoom AI summary)
- **Where:** [Meeting assets for AI Platform - Refinement](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1880357373642414589)
- **Summary:** Performance Summary and Goal Assist will likely follow the same MCP prompt-based pattern as Feedback Summary but need more tools. Lalit owes refined Perf Summary and Goal Assist requirements. Tejas is closing out the Llama vs Gemma token/latency metrics ticket.

### 2026-10-29 — slack
- **Who:** Lalit Maharana / Ankit Sharma
- **Where:** DM with Ankit Sharma — 2026-10-29 12:58 IST
- **Summary:** Lalit confirmed there are recommendations to bring Performance Summary and Goal Assist onto the MCP pattern. Ankit noted MCP tasks could be supported later, once clients support them.

### 2026-10-30 — slack
- **Who:** Ankit Sharma
- **Where:** #pod-ai-platform — 2026-10-29 19:33 IST
- **Summary:** In his DSU update, Ankit said he connected with Tejas about testing ENG-89981 (Super Admin gets no Conversations data in AI Performance Summary). No blockers.

### 2026-11-02 — slack
- **Who:** Zendesk (requester Holly Wenneson, assignee Rachel Scoffield)
- **Where:** [#customerfeedback](https://betterworks.slack.com/archives/C03QDA82H/p1793629811352769?thread_ts=1792072694.027919&cid=C03QDA82H)
- **Summary:** AMC Theatres ticket #43471 (super-admin visibility to performance summary) — fix ENG-89981 passed QA on Rainforest; ticket on-hold pending release.

### 2026-11-11 — gmail
- **Who:** Zoom AI summary — Nellie LeMonier, Jason Bilyeu, Jason Zhang, Ryan Mulready, Cheau-Long Ng
- **Where:** [Meeting assets: Cross team sync on AI Chat (Nov 10)](https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1881499729976073095)
- **Summary:** JB argued that performance summary and feedback summary should not be public MCP tools and should be agent-runtime sub-agents instead. Nellie will run a separate review to classify each tool as public, internal, or sub-agent.

### 2026-11-19 — slack
- **Who:** Hemant Kumar
- **Where:** [#pod-ai-platform](https://betterworks.slack.com/archives/C04N1P7N1PT/p1795058212664249)
- **Summary:** Hemant asked for reviews of two AI Performance Summary bug PRs. ENG-90744 (feedback from the last day of the period is left out) is llm-engine #753. ENG-90743 (NextGen goals over their numeric target are left out of Key Achievements) is llm-engine #752.

### 2026-11-19 — slack
- **Who:** Jira bot (Lalit changed status; creator Rachel Scoffield, assignee Nellie)
- **Where:** [#bot-eng-support-incidents](https://betterworks.slack.com/archives/CAXJ20Y6M/p1795062250916499)
- **Summary:** ENG-90746, AMC Theatres' date error when regenerating an AI Performance Summary, moved from Unreviewed to Waiting For Response.

### 2026-11-19 — slack
- **Who:** Zendesk (Grace Cunningham, AMC; Rachel Scoffield)
- **Where:** [#customerfeedback](https://betterworks.slack.com/archives/C03QDA82H/p1795041132824759?thread_ts=1792072694.027919&cid=C03QDA82H)
- **Summary:** AMC confirmed that the Performance Summary now includes Conversations data for Super Admins. The ENG-89981 fix is working in production and ticket #43471 is pending closure.

### 2026-11-20 — slack
- **Who:** Orphan Record Check bot
- **Where:** #pod-ai-quality — 2026-11-20 09:04 IST
- **Summary:** The Rainforest dsml orphan check found 2 Performance Summary requests that point to a missing `summary_id`; Feedback Summary and Skill Discovery had none.

### 2026-11-23 — slack
- **Who:** Orphan Record Check bot
- **Where:** #pod-ai-quality — 2026-11-23 09:07 IST
- **Summary:** The Rainforest dsml orphan check still shows the same 2 Performance Summary requests pointing to a missing `summary_id` (it also fired on 11-22). This has persisted since 11-20 and nobody has fixed it yet.

### 2026-11-24 — slack
- **Who:** Orphan Record Check bot
- **Where:** #pod-ai-quality — 2026-11-24 09:05 IST
- **Summary:** The Rainforest dsml orphan check still shows 2 Performance Summary requests pointing to a missing `summary_id` (sample request `fe5ec83d-…`). This is the fifth day in a row since 11-20, and it is still not fixed.

### 2026-11-24 — slack
- **Who:** n8n-e2e-notifier
- **Where:** #nextgen-haven-tests — 2026-11-24 18:30 IST
- **Summary:** Haven E2E tests failed on the commit "fix(e2e): make AI Performance Summary tab locators flag-agnostic (#7410)". The Analytics, Conversation and Feedback pods were tagged to investigate.

### 2026-11-25 — slack
- **Who:** Orphan Record Check bot
- **Where:** #pod-ai-quality — 2026-11-25 09:06 IST
- **Summary:** The Rainforest dsml orphan check still shows 2 Performance Summary requests pointing to a missing `summary_id` (sample `fe5ec83d-…`). This is the sixth day in a row since 11-20, and it is still not fixed.

### 2026-11-26 — slack
- **Who:** Orphan Record Check bot
- **Where:** https://betterworks.slack.com/archives/C0B8QJE1BM2/p1795664093870479
- **Summary:** There are still 2 Performance Summary orphans (request `fe5ec83d-…` points to missing `summary_id` `cdac2843-…`). This is the seventh day in a row since 11-20, and it is still not fixed.

### 2026-11-27 — slack
- **Who:** Orphan Record Check bot
- **Where:** https://betterworks.slack.com/archives/C0B8QJE1BM2/p1795750504882709
- **Summary:** There are still 2 Performance Summary orphans in Rainforest dsml (request `fe5ec83d-…` points to missing `summary_id` `cdac2843-…`). This is the eighth day in a row since 11-20, and it is still not fixed.

### 2026-11-29 — slack
- **Who:** Orphan Record Check bot
- **Where:** https://betterworks.slack.com/archives/C0B8QJE1BM2/p1795923414480479
- **Summary:** There are still 2 Performance Summary orphans in Rainforest dsml (request `fe5ec83d-…` points to missing `summary_id` `cdac2843-…`). This is the tenth day in a row since 11-20, and it is still not fixed.

### 2026-11-30 — slack
- **Who:** Orphan Record Check bot
- **Where:** https://betterworks.slack.com/archives/C0B8QJE1BM2/p1796009953458379
- **Summary:** There are still 2 Performance Summary orphans (the same request and `summary_id`). This is the eleventh day in a row, and nobody has picked it up.

### 2026-12-01 — slack
- **Who:** Orphan Record Check bot
- **Where:** https://betterworks.slack.com/archives/C0B8QJE1BM2/p1796096745508789
- **Summary:** The same 2 Performance Summary orphans are still in Rainforest dsml (request `fe5ec83d-…` points to missing `summary_id` `cdac2843-…`). This is the twelfth day in a row, and nobody has picked it up.

### 2026-12-04 — slack
- **Who:** Orphan Record Check bot
- **Where:** https://betterworks.slack.com/archives/C0B8QJE1BM2/p1796355379234789
- **Summary:** Rainforest dsml now shows 0 Performance Summary orphans, along with 0 Feedback Summary and 0 Skill Discovery orphans. The 2 orphans that sat there for 12+ days since 11-20 are resolved.

### 2026-12-04 — slack
- **Who:** Jason Zhang
- **Where:** https://betterworks.slack.com/archives/C04N1P7N1PT/p1796342559410129?thread_ts=1796342559.410129&cid=C04N1P7N1PT
- **Summary:** Jason shared the recording of last night's demo and discussion of "MCP skills for Performance Summary".

### 2026-12-04 — gmail
- **Who:** Ankit Sharma (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883643427608350358
- **Summary:** Ankit shared the write-up for the ENG-91166 spike (Performance Summary in BetterAI: one agent vs parallel sub-agents). It compares four options: a backend tool, an MCP prompt, a skill over MCP, and subagents. The MCP prompt and skill are built and tested in BetterAI with timings compared against the product, but the subagent prototype isn't done yet. Lalit, Nellie and Jason Zhang are cc'd.

### 2026-12-09 — slack
- **Who:** Hemant Kumar
- **Where:** https://betterworks.slack.com/archives/C04N1P7N1PT/p1796782384806889
- **Summary:** PRs for ENG-90745 are up for review (haven #7555, llm-engine #793). Summaries that took 5–8 minutes showed a generic error because the UI stopped polling at 5 minutes while the server allows 8. The polling limit is now 9 minutes.

### 2026-12-09 — slack
- **Who:** Dori Tucker
- **Where:** https://betterworks.slack.com/archives/C0CKK5ZG546/p1796745912244379
- **Summary:** The Duck Creek opportunity lists Performance Summary among the features it asks for, alongside MCP, transcripts and BetterAI.

### 2026-12-09 — gmail
- **Who:** Ankit Sharma (via Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1883643427608350358
- **Summary:** On ENG-91166, Ankit said the sub-agent prototyping will continue in a new spike, ENG-92317. Lalit and Nellie are cc'd.

### 2026-12-09 — gmail
- **Who:** Zoom AI summary (AI Platform Product Acceptance, 8 Dec)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1884076570656477479
- **Summary:** Nellie will do one final check on the Performance Summary ticket before she moves it. Tejas leaves Friday 11 Dec, and Harikrishnan takes over the quality process.

### 2026-12-10 — slack
- **Who:** Nellie LeMonier (via Jira bot)
- **Where:** https://betterworks.slack.com/archives/CAXJ20Y6M/p1796874144868819
- **Summary:** Nellie closed support incident ENG-90746 (AMC Theatres: date error when regenerating the AI Performance Summary), moving it from Waiting For Response to Done.

### 2026-12-22 — gmail
- **Who:** Ankit Sharma (Jira)
- **Where:** https://mail.google.com/mail/?authuser=lalit.maharana@betterworks.com#all/thread-f:1885257076218270533
- **Summary:** ENG-92317 spike: agent-runtime prototype has sub-agents for performance summary (~60s for one person, single run) and feedback summary (11–20s/person); Better AI only, not offerable over MCP; branch not merged.

### 2026-12-23 — slack
- **Who:** JIRA Nudge Bot (#eng-releasemgmt)
- **Where:** https://betterworks.slack.com/archives/C43EBBLCV/p1798018549709549
- **Summary:** Haven v1.4044.0 production release includes ENG-90745 Performance Summary generic-error fix (Hemant Kumar).
