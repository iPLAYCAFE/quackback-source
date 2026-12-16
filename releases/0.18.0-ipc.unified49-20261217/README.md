# Release `0.18.0-ipc.unified49-20261217`

- **Upstream:** `QuackbackIO/quackback` `main` (`ab5db47b844291ba7eb647041dc8fbdee107e4bf`, `v0.18.0` + `#1820`–`#1825` + `#1852`, 0 DB migrations)
- **Widget SDK:** `0.1.7`
- **Schema digest:** `2462ab1004f388ca59b247feb9d69a4c13ea3a7986fb0820c08340d6b5972929` (`ledgerLength: 352`, identical to `unified47`; zero new DB migrations)
- **Patch count:** `21` ordered patches (decomposed 640 KB `02-unified-platform-overlay.patch` into `02a`–`02e` with byte-identical `git write-tree` SHA `a01dd99488e4b86580a8622f3e069c32ed73d46f` on `v0.18.0@6ca7a1f786`; renamed `email-void-handler.ts` → `email-sidecar-handler.ts`; exposed container RSS/JSC heap metrics on `/__ipc-jobs/health`; fixed `1015px` top-nav clipping & `/hc` offscreen push in `31-portal-header-nav-responsive-wrap.patch`)

## Patch Inventory (`21` patches)

| Order | File | SHA-256 (prefix) | Summary |
| --- | --- | --- | --- |
| 1 | `patches/01-build-image-pins.patch` | `395584ad6510` | Digest-pinned oven/bun 1.4.5 build and alpine runtime base images |
| 2 | `patches/02a-platform-db-schema-and-runtime.patch` | `59d5a8018f9b` | Split from 02 (verified byte-identical write-tree SHA a01dd99488e4b86580a8622f3e069c32ed73d46f on v0.18.0): Drizzle 0323..0329 sealed prefix + monotonic 0325..0368, Dockerfile/config, native /api/health/ready platformRelease envelope, /__ipc-jobs/health with container RSS/JSC heap metrics, and storage/job definitions |
| 3 | `patches/02b-mail-sidecar-and-support-retention.patch` | `0e8676441a1d` | Split from 02: EMAIL_SIDECAR_* + provider 'sidecar', renamed email-void-handler.ts -> email-sidecar-handler.ts, auth mail issuance, and support retention/erasure |
| 4 | `patches/02c-workers-ai-adapter-and-assistant.patch` | `7bc1c9f2af7b` | Split from 02: Cloudflare Workers AI adapter, outputBudgetOptions/classificationModelOptions, customer-agent same-origin proxy + liveness gate, and AI assistant/embeddings/spam/translation overrides |
| 5 | `patches/02d-native-host-widget-and-tickets.patch` | `cb7c503ed4ab` | Split from 02: native-host widget bridge v2, widget SDK postmessage/attachment contracts, and native ticket intake |
| 6 | `patches/02e-cookieless-analytics-changelog-and-hc.patch` | `affb0b54ad4f` | Split from 02: cookieless Layer-1 visitor beacon, changelog linked-posts/display-date enhancements, and help-center article feedback |
| 7 | `patches/04-ai-structured-output-nonstream.patch` | `d1853d7e004d` | Add AI_STRUCTURED_OUTPUT_STREAM=false option for one-shot structured chat output and its @tanstack/ai 1.x contract tests |
| 8 | `patches/09-pipeline-files-proxy.patch` | `c2e7752abe69` | Proxy /api/storage/$ files/ keys with attachment, sandbox CSP, and nosniff headers even when S3_PROXY=false (including pipeline PDFs in serve-policy) |
| 9 | `patches/12-generated-and-authz-coverage.patch` | `8f31f79e5739` | Update platform-schema.generated.json (AI_STRUCTURED_OUTPUT_STREAM) and classify nativeHostActionFn in authz-matrix classifications (list_suggestions removed after Stage 3.2 externalization; MATRIX.md updated deterministically by post-apply.py) |
| 10 | `patches/14-ai-error-taxonomy.patch` | `d54d20114c7c` | Emit strict enumerated error taxonomy {httpStatus, errorClass, finishReason, attempt, stage} from safeAIError with zero free-form text, including Cloudflare AI Gateway 2052 / billing_insufficient_balance classification |
| 11 | `patches/15-zero-anonymous-guards.patch` | `130c962b232d` | Enforce Zero-Anonymous session guards in conversation server functions and POST /api/widget/kb-ask (403 ANONYMOUS_DISABLED); GET /api/widget/kb-ask probe returns 200 {data:{enabled:false}} for unauthenticated callers when allowAnonymous is disabled |
| 12 | `patches/16-widget-sign-in-to-chat.patch` | `1f71ff410e43` | Widget shows "Sign in to chat" and emits auth-required when anonymous access is off and the visitor is not identified; readable 413 (Over N MB) and 403 ANONYMOUS_DISABLED upload refusals |
| 13 | `patches/18-v1-conversation-message-attachments.patch` | `f6f36919be50` | GET /api/v1/conversations/:id/messages (and the reply/note responses) return each message's attachments with current read links, as the ticket messages API does; OpenAPI MessageSchema documents the field |
| 14 | `patches/20-reporter-snapshot.patch` | `384e51def8d8` | Reporter snapshot rebased cleanly onto v0.18.0 (Patch 19 dropped; superseded by upstream #1804): copy matching user attributes onto new messenger conversations and public/widget posts at creation and show "When posted" beside "Now" in the admin post customer-context panel |
| 15 | `patches/21-page-view-partition-definers.patch` | `4269871e0a6d` | page_views partition maintenance for a runtime role that does not own page_views via owner-installed SECURITY DEFINER functions (packages/db/ipc/page-view-partition-functions.sql) with DDL fallback |
| 16 | `patches/22-hc-default-locale-links.patch` | `4c908b6f6ee9` | Preserve optional locale override on AskAiAnswerPanel (WidgetHelp intl.locale) and HelpCenterPopularArticles on top of upstream useHelpCenterMainLanguage(), plus default-locale URL tests |
| 17 | `patches/23-hide-branding-env.patch` | `7a63042fe66a` | Add QUACKBACK_HIDE_BRANDING=true environment override in shouldShowPoweredBy and unavailable-page footer |
| 18 | `patches/24-widget-capture-hook.patch` | `87f67a4b7bb6` | Add captureConfig/captureSuspend/captureClose SDK commands and lazy edge capture.js loader hook on native-capture-request |
| 19 | `patches/25-visitor-rollup-sequential-and-bounded.patch` | `a1ab2b9a785b` | Bound computeTopStats with occurred_at < toDate::date (utcDay(now, 2)) to prune future partitions, run refreshVisitorAnalytics daily and (period, surface) scans sequentially, and raise analytics job leaseMs to 120_000 |
| 20 | `patches/30-native-capture-and-lightbox-assets.patch` | `3272da2330b6` | Serve /__ipc-assets/capture.f8c041d4.js and lightbox CSS/JS natively and inject __QUACKBACK_CAPTURE_MANIFEST__ and lightbox assets on portal HTML pages |
| 21 | `patches/31-portal-header-nav-responsive-wrap.patch` | `b16eb2eab1f0` | Switch PortalHeader single-row breakpoint from md to xl and enable md:flex-wrap on portal-nav so 1015px viewports and /hc header links never clip or push links offscreen |

## Post-Apply Step

- `post-apply.py` + `locales-overlay.json`: deterministically merges all 13 `apps/web/src/locales/*.json` overlay keys, updates `MATRIX.md` surface/entry-point counts (`nativeHostActionFn`, `/__ipc-assets/*`, `/__ipc-jobs/health`), and asserts strict Drizzle `_journal.json` monotonicity.
