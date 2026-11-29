# Candidate patch 18: attachments on the v1 conversation messages API

Status: **candidate, not served.** No feedback portal runs this patch. It becomes part of a release only when a
build that includes it is served; that release then gets its own `releases/<release>/` directory with the patch
copied into `patches/`, a `release.json` row, `series` and `SHA256SUMS`, as for every other release.

| | |
| --- | --- |
| Base | upstream `v0.16.1` at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` plus the patches of `0.16.1-void.unified28-20261129` in `series` order |
| Applies after | `17-native-host-contract-v2.patch` |
| File | `18-v1-conversation-message-attachments.patch` (3 files, sha256 `b0afe878ac6fa380a7f028b8b3eabec9072798e3ae26e5a68d1b7da115dc1061`) |
| Database | no migration |
| Widget SDK | unchanged |

Checked with `git apply --check` on both the public unified28 base and the complete unified28 tree, which also
contains the patches withheld under coordinated disclosure. It touches none of the files those patches change.

## What it changes

`GET /api/v1/conversations/:id/messages` (and the message returned by `POST …/reply` and `POST …/note`, which use
the same serializer) gains one field, `attachments`: an array of `{ url, name, contentType, size, … }`, or `null`
when the message has none.

- Why: the read API dropped them. `serializeMessage` mapped every other field of the message DTO but not
  `attachments`, so a message that carries only a screenshot read as an empty `content` with nothing else, and an
  API client could not tell it from a blank message. Support tooling had to open the admin UI to see what a customer
  sent (iPLAYCAFE's support helper `quackback.mjs files` reads the database instead, and the links it finds there
  expire 30 to 31 days after the upload).
- The values are the DTO's own: `listMessages` builds them with `attachmentForClient`
  (`lib/server/messages/message-core.ts`), which gives each private file a current read capability and turns preview
  keys into URLs. No new signing, no new route, no change to who may call the endpoint: it still needs a team-role API
  key with `conversation.view`, the same gate as the rest of the message.
- It mirrors the ticket read API: `serializeTicketMessage` already returns
  `attachments: dto.attachments?.length ? dto.attachments : null`, and `GET /api/v1/tickets/:id/messages` returns the
  attachments of a conversation that has a ticket. The two read APIs now agree.
- The OpenAPI `MessageSchema` documents the field (`MessageAttachmentSchema`, same four documented fields as the
  ticket message attachment) and says that a file-pipeline link stays valid for 30 to 31 days.

## Upstream fit

- Three files, no behaviour change outside the serializer and its schema. It is written so it can be offered
  upstream as is.
- Additive for clients: a new nullable field on an existing object.

## Tests

Run in `apps/web` with `bunx vitest run`:

- `src/routes/api/v1/conversations/__tests__/serialize.test.ts`:
  - the existing exact-shape test now expects `attachments: null`
  - new: an attachment-only visitor message returns its attachment unchanged, with an empty `content`
  - new: a DTO without attachments (or with an empty list) gives `null`

Results:

- Public unified28 tree plus this patch: `src/routes/api/v1/conversations`, `src/routes/api/v1/tickets` and
  `src/lib/server/domains/api` (OpenAPI coverage and contract tests included): 33 files, 433 tests pass, 58 skipped.
- Without the source change, all 3 serializer tests above fail.
- Complete unified28 tree plus this patch: the same suites pass. `src/lib/server/mcp` shows 6 failures in 5 files
  (tool listing counts, a 413 message, a database-only golden test); the list is identical without this patch.
- `tsc --noEmit` in `apps/web`: the same error count with and without the patch in a scratch install, none in the
  changed files.

## Before any release

Re-run `git apply --check` on the complete tree of the release being cut, and rebase if needed.
