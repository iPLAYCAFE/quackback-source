# Release `0.18.0-ipc.unified58-20270101`

- **Status:** `unified57` plus patch `40`. Prepared, not served. `servedImageDigest` and `servedAt` stay `null` here; rollout receipts live in `iPLAYCAFE/platform` `docs/receipts/`.
- **Upstream:** as `unified57`: `QuackbackIO/quackback` `main` at `c9a95ecc380d53560c1e55a493c5a8e5cf87dc79` (`#2460`).
- **Schema digest:** `9eaefdb0d5a7ef76cbc82df3db55a224a7f98174643119747b7ea685f6b811f2` (`ledgerLength: 361`): no new migration, so `unified57` can still serve the same database.
- **Patch count:** `30` ordered patches. The 29 patches of `unified57` are byte-identical.

## What is new

- **40:** Upstream mutes Quackback AI for good once a teammate has replied in a conversation, so a customer who comes back later with another question waits for a person. With `ASSISTANT_RESUME_AFTER_TEAM_MINUTES` set to a whole number above 0, Quackback AI answers a customer message that arrives at least that many minutes after the last teammate reply. It reads the teammate's replies as part of the thread.
  - **It stays silent** while the conversation is assigned to a teammate or a team (a teammate who replies in the inbox is assigned automatically; an API key is not), in a conversation paired with a customer ticket, and after a hand-off the team has not answered yet, or one made because the customer asked for a person, was upset or repeated themselves, for safety, or to confirm an action.
  - **It may answer after a hand-off** made for an error, low confidence or a missing ability, once a teammate has replied to it.
  - A teammate who replies while the model is working wins: that answer is dropped. A failed turn hands the conversation to the team, as before.
  - **Unset (the default) is the upstream rule,** so a portal changes only when its environment sets the variable. Workflow steps keep the upstream rule.

## Patch Inventory (`30` patches)

| Order | File | SHA-256 (prefix) | Summary |
| --- | --- | --- | --- |
| 1 | `patches/01-build-image-pins.patch` | `395584ad6510` | Digest-pinned oven/bun 1.4.5 build and alpine runtime base images |
| 2 | `patches/02a-platform-db-schema-and-runtime.patch` | `1ee17cfc6936` | Split from 02 (verified byte-identical write-tree SHA a01dd99488e4b86580a8622f3e069c32ed73d46f on v0.18.0): Drizzle 0323..0329 sealed prefix + monotonic 0325..0377 (upstream 0369..0377 keep their SQL and get later journal times), Dockerfile/config, native /api/health/ready platformRelease envelope, /__ipc-jobs/health with container RSS/JSC heap metrics, and storage/job definitions |
| 3 | `patches/02b-mail-sidecar-and-support-retention.patch` | `7d02c13f0ffc` | Split from 02: EMAIL_SIDECAR_* + provider 'sidecar', renamed email-void-handler.ts -> email-sidecar-handler.ts, auth mail issuance, and support retention/erasure |
| 4 | `patches/02c-workers-ai-adapter-and-assistant.patch` | `bee75b9576c0` | Split from 02: Cloudflare Workers AI adapter, outputBudgetOptions/classificationModelOptions, customer-agent same-origin proxy + liveness gate, and AI assistant/embeddings/spam/translation overrides |
| 5 | `patches/02d-native-host-widget-and-tickets.patch` | `04f14b1a5975` | Split from 02: native-host widget bridge v2, widget SDK postmessage/attachment contracts, and native ticket intake |
| 6 | `patches/02e-cookieless-analytics-changelog-and-hc.patch` | `bae9cd67d357` | Split from 02: a test that the visitor beacon stays cookieless (upstream does that itself since #2437), changelog enhancements that upstream does not have yet, and help-center article feedback |
| 7 | `patches/04-ai-structured-output-nonstream.patch` | `9a8dd7ecead3` | Add AI_STRUCTURED_OUTPUT_STREAM=false option for one-shot structured chat output and its @tanstack/ai 1.x contract tests |
| 8 | `patches/09-pipeline-files-proxy.patch` | `2a649a364ad8` | Proxy /api/storage/$ files/ keys with attachment, sandbox CSP, and nosniff headers even when S3_PROXY=false (including pipeline PDFs in serve-policy) |
| 9 | `patches/12-generated-and-authz-coverage.patch` | `88c5dfa6d6f5` | Update platform-schema.generated.json (AI_STRUCTURED_OUTPUT_STREAM) and classify nativeHostActionFn in authz-matrix classifications (list_suggestions removed after Stage 3.2 externalization; MATRIX.md updated deterministically by post-apply.py) |
| 10 | `patches/14-ai-error-taxonomy.patch` | `bdd9c95204a8` | Emit strict enumerated error taxonomy {httpStatus, errorClass, finishReason, attempt, stage} from safeAIError with zero free-form text, including Cloudflare AI Gateway 2052 / billing_insufficient_balance classification |
| 11 | `patches/15-zero-anonymous-guards.patch` | `f3b705b5cfd4` | Enforce Zero-Anonymous session guards in conversation server functions and POST /api/widget/kb-ask (403 ANONYMOUS_DISABLED); GET /api/widget/kb-ask probe returns 200 {data:{enabled:false}} for unauthenticated callers when allowAnonymous is disabled |
| 12 | `patches/16-widget-sign-in-to-chat.patch` | `3540fd62ef98` | Widget shows "Sign in to chat" and emits auth-required when anonymous access is off and the visitor is not identified; readable 413 (Over N MB) and 403 ANONYMOUS_DISABLED upload refusals |
| 13 | `patches/18-v1-conversation-message-attachments.patch` | `85609241cbc5` | GET /api/v1/conversations/:id/messages (and the reply/note responses) return each message's attachments with current read links, as the ticket messages API does; OpenAPI MessageSchema documents the field |
| 14 | `patches/20-reporter-snapshot.patch` | `d61927338b8c` | Reporter snapshot rebased onto main 63cecd895 (public-posts.ts: snapshot block kept beside upstream createOnce receipt/anon-charge wrapper from #1863/#1958/#1964; Patch 19 dropped; superseded by upstream #1804): copy matching user attributes onto new messenger conversations and public/widget posts at creation and show "When posted" beside "Now" in the admin post customer-context panel |
| 15 | `patches/21-page-view-partition-definers.patch` | `4269871e0a6d` | page_views partition maintenance for a runtime role that does not own page_views via owner-installed SECURITY DEFINER functions (packages/db/ipc/page-view-partition-functions.sql) with DDL fallback |
| 16 | `patches/22-hc-default-locale-links.patch` | `4c908b6f6ee9` | Preserve optional locale override on AskAiAnswerPanel (WidgetHelp intl.locale) and HelpCenterPopularArticles on top of upstream useHelpCenterMainLanguage(), plus default-locale URL tests |
| 17 | `patches/23-hide-branding-env.patch` | `fb2855d99097` | Add QUACKBACK_HIDE_BRANDING=true environment override in shouldShowPoweredBy and unavailable-page footer |
| 18 | `patches/24-widget-capture-hook.patch` | `96ce0ad5bd2e` | Add captureConfig/captureSuspend/captureClose SDK commands and lazy edge capture.js loader hook on native-capture-request |
| 19 | `patches/25-visitor-rollup-sequential-and-bounded.patch` | `54cf90686796` | Bound computeTopStats with occurred_at < toDate::date (utcDay(now, 2)) to prune future partitions, run refreshVisitorAnalytics daily and (period, surface) scans sequentially, and raise analytics job leaseMs to 120_000 |
| 20 | `patches/30-native-capture-and-lightbox-assets.patch` | `1bde72c718cb` | Serve vp-pack Capture Studio asset (capture.59075dcc.js) & lightbox assets natively |
| 21 | `patches/31-portal-header-nav-responsive-wrap.patch` | `d470fee0b82d` | Switch PortalHeader single-row breakpoint from md to xl and enable md:flex-wrap on portal-nav so 1015px viewports and /hc header links never clip or push links offscreen |
| 22 | `patches/32-host-session-sign-in-methods.patch` | `fbbec0b2e411` | A session made from a host app's identity token cannot change how the person signs in (link a provider, address, password, two-factor, client grants), whatever its scope; identify accepts `exclusive` for a session no other browser holds |
| 23 | `patches/33-own-sign-in-for-keys.patch` | `3cb1572bf0c2` | Keys, recovery codes, the widget secret and copied invitation links ask for a sign-in of the portal. So does the look at a waiting command-line sign-in that upstream added in #2456 |
| 24 | `patches/34-mail-operation-ids.patch` | `002cea37f67e` | Every email names its operation, so the mail sidecar accepts it: rating request, status page confirmation, test emails, install instructions, notices to managers, setup and plan emails, and the team notice of a first email. A test finds a sender that names none |
| 25 | `patches/35-erase-invitations-and-status-requests.patch` | `fb289645deea` | support-erase also deletes the invitations (with their links) and the status page requests that hold one of the person's addresses, and counts them in the plan |
| 26 | `patches/36-suggest-post-ids.patch` | `63e723805f13` | GET /api/v1/apps/suggest answers with the similar posts instead of 500 (the id it reads is already a post_ id), and leaves out posts that were merged into another or whose board was deleted, as the text search does |
| 27 | `patches/37-changelog-poll-and-columns.patch` | `6b742980c642` | An open widget looks for a new changelog entry every ten minutes instead of every minute, and the public changelog list reads only the columns it returns (no embedding). Tests cover both |
| 28 | `patches/38-erase-lock-order.patch` | `7d4f3a01e3db` | support-erase locks the person's principal first (the order upstream takes since #2407), and then waits at most 200 ms for any row of theirs: it rolls back and tries again instead of ending in a deadlock with a message, a ticket or a post of the same person, and nothing new can join a person who is being erased. Tests run both orders on two connections |
| 29 | `patches/39-erase-and-inbound-mail-tests.patch` | `a2081156c574` | Tests only: support-erase of somebody who edited posts and comments (upstream #2442), and a reply through the mail sidecar while its sender is merged into an account (upstream #2444) |
| 30 | `patches/40-assistant-resume-after-team.patch` | `e3b11090f0c2` | ASSISTANT_RESUME_AFTER_TEAM_MINUTES=<n>: Quackback AI answers again when a customer returns after n quiet minutes since the last teammate reply, unless the conversation is assigned, paired with a ticket, or handed off in a way that stays with the team. Unset keeps the upstream rule |

## Post-Apply Step

- `post-apply.py` + `locales-overlay.json`: unchanged from `unified57`.
