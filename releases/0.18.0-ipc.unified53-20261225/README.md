# Release `0.18.0-ipc.unified53-20261225`

- **Status:** the patches of `unified52` moved to a newer upstream commit. `servedImageDigest` and `servedAt` stay `null` here; rollout receipts live in `iPLAYCAFE/platform` `docs/receipts/`.
- **Upstream:** `QuackbackIO/quackback` `main` at `1a273bdde7143de3addf45bc6394002575efa7f9` (`#2396`), 282 commits after the base of `unified52`. App `0.18.0`, widget SDK `0.1.7`, `bun.lock` `ef5c9fe0...`.
- **Schema digest:** `9eaefdb0d5a7ef76cbc82df3db55a224a7f98174643119747b7ea685f6b811f2` (`ledgerLength: 361`): nine additive upstream migrations, `0369` to `0377`.
- **Patch count:** `22` ordered patches, the same files as `unified52`. 5 are byte-identical; the others were rebased. The number `51` belongs to a draft that this release replaces.

## What changed in the rebase

- **02a:** the nine upstream migrations keep their SQL. Their journal times are moved after our last entry, because Drizzle skips a migration whose time is not later than the newest one in the ledger.
- **02b:** the mail operation id now wraps upstream's `deliverInboundNotification`.
- **02d:** the replay lookup for a native submission runs first in the ticket transaction, then upstream's locked ticket type check.
- **02e:** fields that upstream now has itself (`displayDate`, `featuredImageUrl`, the extra entry fields) are upstream's. The patch keeps only a looser `featuredImageUrl` that accepts a relative `/api/storage/` path.
- **12, 20, 23:** both sides kept.
- **31:** the smaller form from the draft `unified51`: navigation items use `px-2.5` and may wrap.
- **14, 20 and others:** hunks that replaced a whole file only because of line endings are now small.

## Patch Inventory (`22` patches)

| Order | File | SHA-256 (prefix) | Summary |
| --- | --- | --- | --- |
| 1 | `patches/01-build-image-pins.patch` | `395584ad6510` | Digest-pinned oven/bun 1.4.5 build and alpine runtime base images |
| 2 | `patches/02a-platform-db-schema-and-runtime.patch` | `1ee17cfc6936` | Split from 02 (verified byte-identical write-tree SHA a01dd99488e4b86580a8622f3e069c32ed73d46f on v0.18.0): Drizzle 0323..0329 sealed prefix + monotonic 0325..0377 (upstream 0369..0377 keep their SQL and get later journal times), Dockerfile/config, native /api/health/ready platformRelease envelope, /__ipc-jobs/health with container RSS/JSC heap metrics, and storage/job definitions |
| 3 | `patches/02b-mail-sidecar-and-support-retention.patch` | `7d02c13f0ffc` | Split from 02: EMAIL_SIDECAR_* + provider 'sidecar', renamed email-void-handler.ts -> email-sidecar-handler.ts, auth mail issuance, and support retention/erasure |
| 4 | `patches/02c-workers-ai-adapter-and-assistant.patch` | `bee75b9576c0` | Split from 02: Cloudflare Workers AI adapter, outputBudgetOptions/classificationModelOptions, customer-agent same-origin proxy + liveness gate, and AI assistant/embeddings/spam/translation overrides |
| 5 | `patches/02d-native-host-widget-and-tickets.patch` | `04f14b1a5975` | Split from 02: native-host widget bridge v2, widget SDK postmessage/attachment contracts, and native ticket intake |
| 6 | `patches/02e-cookieless-analytics-changelog-and-hc.patch` | `e0cab9b16bc8` | Split from 02: cookieless Layer-1 visitor beacon, changelog enhancements that upstream does not have yet, and help-center article feedback |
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

## Post-Apply Step

- `post-apply.py` + `locales-overlay.json`: unchanged from `unified52`.
