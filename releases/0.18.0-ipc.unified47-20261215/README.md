# Release `0.18.0-ipc.unified47-20261215`

- **Upstream:** `QuackbackIO/quackback` tag `v0.18.0` (`6ca7a1f786ca683220675ad3f76aa606e572cad3`)
- **Widget SDK:** `0.1.7`
- **Schema digest:** `2462ab1004f388ca59b247feb9d69a4c13ea3a7986fb0820c08340d6b5972929` (`ledgerLength: 352`, identical to `unified46`; zero new DB migrations)
- **Patch count:** `16` ordered patches (`18 -> 16` shrink from `unified46`: dropped `06-api-mcp-list-suggestions.patch`; folded `28-native-jobs-health-endpoint.patch` `/__ipc-jobs/health` into `02-unified-platform-overlay.patch`; trimmed `12-generated-and-authz-coverage.patch` & `post-apply.py`; kept Capture Studio patches `24` & `30` intact)

## Patch Inventory (`16` patches)

| Order | File | SHA-256 (prefix) | Summary |
| --- | --- | --- | --- |
| 1 | `patches/01-build-image-pins.patch` | `395584ad6510` | Digest-pinned oven/bun 1.4.5 build and alpine runtime base images |
| 2 | `patches/02-unified-platform-overlay.patch` | `310119b4db4e` | Unified platform overlay rebased onto v0.18.0 (6ca7a1f786): EMAIL_SIDECAR_* + provider 'sidecar' only, cookieless Layer-1 analytics, outputBudgetOptions+classificationModelOptions, Drizzle 0323..0329+0324 sealed prefix + 0325..0368 monotonic when (0367=1791244800060, 0368=1791244800070), folded 10-customer-agent-same-origin-proxy, 17-native-host-contract-v2, 27-platform-release-ready-envelope, 28-native-jobs-health-endpoint (/__ipc-jobs/health), 31-customer-agent-liveness-gate, and 32 overlay test repairs |
| 3 | `patches/04-ai-structured-output-nonstream.patch` | `d1853d7e004d` | Add AI_STRUCTURED_OUTPUT_STREAM=false option for one-shot structured chat output and its @tanstack/ai 1.x contract tests |
| 4 | `patches/09-pipeline-files-proxy.patch` | `c2e7752abe69` | Proxy /api/storage/$ files/ keys with attachment, sandbox CSP, and nosniff headers even when S3_PROXY=false (including pipeline PDFs in serve-policy) |
| 5 | `patches/12-generated-and-authz-coverage.patch` | `8f31f79e5739` | Update platform-schema.generated.json (AI_STRUCTURED_OUTPUT_STREAM) and classify nativeHostActionFn in authz-matrix classifications (list_suggestions removed after Stage 3.2 externalization; MATRIX.md updated deterministically by post-apply.py) |
| 6 | `patches/14-ai-error-taxonomy.patch` | `d54d20114c7c` | Emit strict enumerated error taxonomy {httpStatus, errorClass, finishReason, attempt, stage} from safeAIError with zero free-form text, including Cloudflare AI Gateway 2052 / billing_insufficient_balance classification |
| 7 | `patches/15-zero-anonymous-guards.patch` | `130c962b232d` | Enforce Zero-Anonymous session guards in conversation server functions and POST /api/widget/kb-ask (403 ANONYMOUS_DISABLED); GET /api/widget/kb-ask probe returns 200 {data:{enabled:false}} for unauthenticated callers when allowAnonymous is disabled |
| 8 | `patches/16-widget-sign-in-to-chat.patch` | `1f71ff410e43` | Widget shows "Sign in to chat" and emits auth-required when anonymous access is off and the visitor is not identified; readable 413 (Over N MB) and 403 ANONYMOUS_DISABLED upload refusals |
| 9 | `patches/18-v1-conversation-message-attachments.patch` | `f6f36919be50` | GET /api/v1/conversations/:id/messages (and the reply/note responses) return each message's attachments with current read links, as the ticket messages API does; OpenAPI MessageSchema documents the field |
| 10 | `patches/20-reporter-snapshot.patch` | `384e51def8d8` | Reporter snapshot rebased cleanly onto v0.18.0 (Patch 19 dropped; superseded by upstream #1804): copy matching user attributes onto new messenger conversations and public/widget posts at creation and show "When posted" beside "Now" in the admin post customer-context panel |
| 11 | `patches/21-page-view-partition-definers.patch` | `4269871e0a6d` | page_views partition maintenance for a runtime role that does not own page_views via owner-installed SECURITY DEFINER functions (packages/db/ipc/page-view-partition-functions.sql) with DDL fallback |
| 12 | `patches/22-hc-default-locale-links.patch` | `4c908b6f6ee9` | Preserve optional locale override on AskAiAnswerPanel (WidgetHelp intl.locale) and HelpCenterPopularArticles on top of upstream useHelpCenterMainLanguage(), plus default-locale URL tests |
| 13 | `patches/23-hide-branding-env.patch` | `7a63042fe66a` | Add QUACKBACK_HIDE_BRANDING=true environment override in shouldShowPoweredBy and unavailable-page footer |
| 14 | `patches/24-widget-capture-hook.patch` | `87f67a4b7bb6` | Add captureConfig/captureSuspend/captureClose SDK commands and lazy edge capture.js loader hook on native-capture-request |
| 15 | `patches/25-visitor-rollup-sequential-and-bounded.patch` | `a1ab2b9a785b` | Bound computeTopStats with occurred_at < toDate::date (utcDay(now, 2)) to prune future partitions, run refreshVisitorAnalytics daily and (period, surface) scans sequentially, and raise analytics job leaseMs to 120_000 |
| 16 | `patches/30-native-capture-and-lightbox-assets.patch` | `3272da2330b6` | Serve /__ipc-assets/capture.f8c041d4.js and lightbox CSS/JS natively and inject __QUACKBACK_CAPTURE_MANIFEST__ and lightbox assets on portal HTML pages |

## Post-Apply Step

- `post-apply.py` + `locales-overlay.json`: deterministically merges all 13 `apps/web/src/locales/*.json` overlay keys, updates `MATRIX.md` surface/entry-point counts (`nativeHostActionFn`, `/__ipc-assets/*`, `/__ipc-jobs/health`), and asserts strict Drizzle `_journal.json` monotonicity.
