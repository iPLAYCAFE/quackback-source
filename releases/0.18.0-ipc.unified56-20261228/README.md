# Release `0.18.0-ipc.unified56-20261228`

- **Status:** `unified55` on a newer upstream commit, plus two patches. `servedImageDigest` and `servedAt` stay `null` here; rollout receipts live in `iPLAYCAFE/platform` `docs/receipts/`.
- **Upstream:** `QuackbackIO/quackback` `main` at `8dae7594caa513cc9ddcde88d79bd67b34d938d1` (`#2437`), five commits after `unified55`. App `0.18.0`, widget SDK `0.1.7`, `bun.lock` `ef5c9fe0...`.
- **Schema digest:** `9eaefdb0d5a7ef76cbc82df3db55a224a7f98174643119747b7ea685f6b811f2` (`ledgerLength: 361`): no new migration.
- **Patch count:** `28` ordered patches. Of the 26 patches of `unified55`, 25 are byte-identical; `02e` lost its change of the visitor beacon.

## What is new

- **37:** An open widget looks for a new changelog entry every ten minutes. It did so every minute, and each time the server read the whole first page with its text. The public changelog list also reads only the columns it returns; it read the search embedding of every entry too. In a widget that stays open, the badge, the "What's new" card and the open changelog list can show a new entry up to ten minutes later than before. Tests cover both.
- **38:** support-erase locks the person's principal before the account, the order upstream takes since #2407, so an erasure and a profile save of the same person wait for each other instead of ending in a deadlock. A test runs both at once.
- **02e:** The portal's visitor beacon is upstream's own file again: since `#2437` upstream keeps no visitor id in a cookie either. The test that guards this stays.
- **From upstream:** the portal keeps no visitor id in a cookie (`#2437`); session replays, off by default, leave out names in labels and addresses (`#2436`); a task with a Unicode line separator and the text after a long quoted list are kept (`#2417`, `#2409`); promotions and profile edits are safe against a removal at the same time (`#2407`).

## Patch Inventory (`28` patches)

| Order | File | SHA-256 (prefix) | Summary |
| --- | --- | --- | --- |
| 1 | `patches/01-build-image-pins.patch` | `395584ad6510` | Digest-pinned oven/bun 1.4.5 build and alpine runtime base images |
| 2 | `patches/02a-platform-db-schema-and-runtime.patch` | `1ee17cfc6936` | Split from 02 (verified byte-identical write-tree SHA a01dd99488e4b86580a8622f3e069c32ed73d46f on v0.18.0): Drizzle 0323..0329 sealed prefix + monotonic 0325..0377 (upstream 0369..0377 keep their SQL and get later journal times), Dockerfile/config, native /api/health/ready platformRelease envelope, /__ipc-jobs/health with container RSS/JSC heap metrics, and storage/job definitions |
| 3 | `patches/02b-mail-sidecar-and-support-retention.patch` | `7d02c13f0ffc` | Split from 02: EMAIL_SIDECAR_* + provider 'sidecar', renamed email-void-handler.ts -> email-sidecar-handler.ts, auth mail issuance, and support retention/erasure |
| 4 | `patches/02c-workers-ai-adapter-and-assistant.patch` | `bee75b9576c0` | Split from 02: Cloudflare Workers AI adapter, outputBudgetOptions/classificationModelOptions, customer-agent same-origin proxy + liveness gate, and AI assistant/embeddings/spam/translation overrides |
| 5 | `patches/02d-native-host-widget-and-tickets.patch` | `04f14b1a5975` | Split from 02: native-host widget bridge v2, widget SDK postmessage/attachment contracts, and native ticket intake |
| 6 | `patches/02e-cookieless-analytics-changelog-and-hc.patch` | `bae9cd67d357` | Split from 02: a test that the visitor beacon stays cookieless (upstream does that itself since #2437), changelog enhancements that upstream does not have yet, and help-center article feedback |
| 7 | `patches/04-ai-structured-output-nonstream.patch` | `d1853d7e004d` | Add AI_STRUCTURED_OUTPUT_STREAM=false option for one-shot structured chat output and its @tanstack/ai 1.x contract tests |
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
| 23 | `patches/33-own-sign-in-for-keys.patch` | `0835b59d71b8` | Keys, recovery codes, the widget secret and copied invitation links ask for a sign-in of the portal |
| 24 | `patches/34-mail-operation-ids.patch` | `002cea37f67e` | Every email names its operation, so the mail sidecar accepts it: rating request, status page confirmation, test emails, install instructions, notices to managers, setup and plan emails, and the team notice of a first email. A test finds a sender that names none |
| 25 | `patches/35-erase-invitations-and-status-requests.patch` | `fb289645deea` | support-erase also deletes the invitations (with their links) and the status page requests that hold one of the person's addresses, and counts them in the plan |
| 26 | `patches/36-suggest-post-ids.patch` | `63e723805f13` | GET /api/v1/apps/suggest answers with the similar posts instead of 500 (the id it reads is already a post_ id), and leaves out posts that were merged into another or whose board was deleted, as the text search does |
| 27 | `patches/37-changelog-poll-and-columns.patch` | `6b742980c642` | An open widget looks for a new changelog entry every ten minutes instead of every minute, and the public changelog list reads only the columns it returns (no embedding). Tests cover both |
| 28 | `patches/38-erase-lock-order.patch` | `7018a1ee6d68` | support-erase locks the person's principal before the account, the order upstream takes since #2407, so an erasure and a profile save of the same person wait for each other instead of ending in a deadlock. A test runs both at once |

## Post-Apply Step

- `post-apply.py` + `locales-overlay.json`: unchanged from `unified55`.
