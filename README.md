# Quackback, as modified and served by iPLAYCAFE: Corresponding Source

iPLAYCAFE runs a modified version of [Quackback](https://github.com/QuackbackIO/quackback),
the open-source feedback and support platform, at its feedback portals. Quackback is licensed
under the GNU Affero General Public License, version 3 (AGPL-3.0). Section 13 of that license
says that users who interact with a modified version over a network must be offered its
Corresponding Source. This repository is that offer.

It does not copy Quackback. Each release here names an exact upstream commit and the ordered
patches that iPLAYCAFE applies to it, plus the recipe that builds the served container image.
The upstream source together with these patches is the source of the program you used.

## Releases

| Release | Served at | Upstream | Patches |
| --- | --- | --- | --- |
| [`0.18.0-ipc.unified58-20270101`](releases/0.18.0-ipc.unified58-20270101/) | not served yet: `unified57` plus patch 40, which is off unless a portal turns it on | `main` (`v0.18.0+`, `#2460`) at `c9a95ecc380d53560c1e55a493c5a8e5cf87dc79` | 30 in order + `post-apply.py`: all 30 published (`complete: true`) |
| [`0.18.0-ipc.unified57-20261230`](releases/0.18.0-ipc.unified57-20261230/) | all portals since 2026-12-30 (03:01Z; five of them since 2026-12-31): `unified56` on a newer upstream commit, a corrected patch 38 and new tests | `main` (`v0.18.0+`, `#2460`) at `c9a95ecc380d53560c1e55a493c5a8e5cf87dc79` | 29 in order + `post-apply.py`: all 29 published (`complete: true`) |
| [`0.18.0-ipc.unified56-20261228`](releases/0.18.0-ipc.unified56-20261228/) | all six portals, 2026-12-28 (17:37Z) to 2026-12-30: `unified55` on a newer upstream commit, plus patches 37 and 38 | `main` (`v0.18.0+`, `#2437`) at `8dae7594caa513cc9ddcde88d79bd67b34d938d1` | 28 in order + `post-apply.py`: all 28 published (`complete: true`) |
| [`0.18.0-ipc.unified55-20261225`](releases/0.18.0-ipc.unified55-20261225/) | all six portals, 2026-12-25 (20:34Z) to 2026-12-28: `unified54` on a newer upstream commit, plus patch 36 | `main` (`v0.18.0+`, `#2410`) at `5524b328a1628045cfa7d7a02654e2168c93aafd` | 26 in order + `post-apply.py`: all 26 published (`complete: true`) |
| [`0.18.0-ipc.unified54-20261225`](releases/0.18.0-ipc.unified54-20261225/) | all six portals on 2026-12-25 (15:28Z to 20:34Z): `unified53` plus patches 33 to 35 | `main` (`v0.18.0+`, `#2396`) at `1a273bdde7143de3addf45bc6394002575efa7f9` | 25 in order + `post-apply.py`: all 25 published (`complete: true`) |
| [`0.18.0-ipc.unified53-20261225`](releases/0.18.0-ipc.unified53-20261225/) | all six portals on 2026-12-25: the patches of `unified52` on a newer upstream commit | `main` (`v0.18.0+`, `#2396`) at `1a273bdde7143de3addf45bc6394002575efa7f9` | 22 in order + `post-apply.py`: all 22 published (`complete`) |
| [`0.18.0-ipc.unified52-20261223`](releases/0.18.0-ipc.unified52-20261223/) | all six portals, 2026-12-23 to 2026-12-25: `unified50` plus patch 32 (host-made sessions cannot change sign-in methods) | `main` (`v0.18.0+`, `#2021`) at `8ffbea1ea9c7d9ec5b298dac6cf1a5570229c84f` | 22 in order + `post-apply.py`: all 22 published (`complete`) |
| [`0.18.0-ipc.unified50-20261219`](releases/0.18.0-ipc.unified50-20261219/) | all six portals, 2026-12-19 to 2026-12-23 | `main` (`v0.18.0+`, `#2021`) at `8ffbea1ea9c7d9ec5b298dac6cf1a5570229c84f` | 21 in order + `post-apply.py`: all 21 published (`complete`) |
| [`0.18.0-ipc.unified49-20261217`](releases/0.18.0-ipc.unified49-20261217/) | all six portals from 2026-12-17 (Capture Studio `capture.59075dcc.js` vp-pack parity) | `main` (`v0.18.0+`) at `ab5db47b844291ba7eb647041dc8fbdee107e4bf` | 21 in order + `post-apply.py`: all 21 published (`complete`) |
| [`0.18.0-ipc.unified48-20261217`](releases/0.18.0-ipc.unified48-20261217/) | `v0.18.0` + `#1820`–`#1825` + `#1852` convergence (`02` split into `02a`–`02e` with byte-identical tree proof, `email-sidecar-handler.ts`, `/__ipc-jobs/health` RSS/JSC heap metrics, `1015px` top-nav wrap fix `31`) | `main` (`v0.18.0+`) at `ab5db47b844291ba7eb647041dc8fbdee107e4bf` | 21 in order + `post-apply.py`: all 21 published (`complete`) |
| [`0.18.0-ipc.unified47-20261215`](releases/0.18.0-ipc.unified47-20261215/) | Stage 3.2 `v0.18.0` fork-shrink release (`06` externalized, `28` folded into `02`, Capture Studio `24`/`30` retained) | `v0.18.0` at `6ca7a1f786ca683220675ad3f76aa606e572cad3` | 16 in order + `post-apply.py`: all 16 published (`complete`) |
| [`0.18.0-ipc.unified46-20261215`](releases/0.18.0-ipc.unified46-20261215/) | Stage 3.1 `v0.18.0` convergence release (`19` dropped, `10`/`17`/`27`/`31`/`32` folded into `02`, monotonic `0367`/`0368`, deterministic `post-apply.py`) | `v0.18.0` at `6ca7a1f786ca683220675ad3f76aa606e572cad3` | 18 in order + `post-apply.py`: all 18 published (`complete`) |
| [`0.17.0-ipc.unified45-20261215`](releases/0.17.0-ipc.unified45-20261215/) | all six portals from 2026-12-15, until `unified47` | `v0.17.0` at `515b6cd26ee11fba5ff62d11238454977127625c` | 24 in order: all 24 published (`complete`) |
| [`0.17.0-ipc.unified44-20261214`](releases/0.17.0-ipc.unified44-20261214/) | all six portals from 2026-12-14 | `v0.17.0` (`main`) at `adf4b741f3857a9cc90d1f6896526d70b6cb9557` | 25 in order: all 25 published (`complete`) |
| [`0.17.0-ipc.unified43-20261214`](releases/0.17.0-ipc.unified43-20261214/) | all six portals on 2026-12-14 | `v0.17.0` (`main`) at `adf4b741f3857a9cc90d1f6896526d70b6cb9557` | 23 in order: all 23 published (`complete`) |
| [`0.16.1-ipc.unified42-20261213`](releases/0.16.1-ipc.unified42-20261213/) | all six portals from 2026-12-13 | `v0.16.1` (`main`) at `44525708a50c1762558c644cd02529e92d171773` | 23 in order: all 23 published (`complete`) |
| [`0.16.1-ipc.unified41-20261213`](releases/0.16.1-ipc.unified41-20261213/) | all six portals on 2026-12-13 | `v0.16.1` (`main`) at `2bc5a73be2b19614e4a418a41a4f7cf506f3f819` | 23 in order: all 23 published (`complete`) |
| [`0.16.1-ipc.unified40-20261213`](releases/0.16.1-ipc.unified40-20261213/) | all six portals on 2026-12-13 | `v0.16.1` (`main`) at `e2b483973ce5ea5ad1443f50c7df11ba2c79b2e6` | 23 in order: all 23 published (`complete`) |
| [`0.16.1-ipc.unified39-20261207`](releases/0.16.1-ipc.unified39-20261207/) | `fb-dev` canary (`feedback.iplaycafe.dev`) on 2026-12-07 (12:31Z UTC), then in production on `fb-ipc` (`feedback.iplaycafe.app`, Bunny Magic Containers `SG` with the `fb-sidecar-ipc` sidecar; platform pin merged 2026-12-07 12:56Z) and the other brand portals | `v0.16.1` (`main`) at `4771f12746170fa1b34ca197ffe66df67507f0b1` | 25 in order: all 25 published (`complete`) |
| [`0.16.1-void.unified38-20261206`](releases/0.16.1-void.unified38-20261206/) | all six iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `fb-gsc.iplaycafe.dev`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`, `feedback.iplaycafe.app`) on 2026-12-06 (complete by 11:53Z) | `v0.16.1` (`main`) at `b936c6ade287e5ddd58fe80a5fa0d059dce1fec2` | 28 in order: all 28 published (`complete`) |
| [`0.16.1-void.unified37-20261206`](releases/0.16.1-void.unified37-20261206/) | `fb-dev` canary (`feedback.iplaycafe.dev`) on 2026-12-06 (05:25Z UTC) | `v0.16.1` (`main`) at `c0a6c633a687bc1b6dc581e9df2f1a57c100b43a` | 28 in order: all 28 published (`complete`) |
| [`0.16.1-void.unified36-20261206`](releases/0.16.1-void.unified36-20261206/) | all six iPLAYCAFE and brand feedback portals on 2026-12-05 (complete by 18:55Z) | `v0.16.1` (`main`) at `aa7e4f3f3a344fc1ff98b0df8cfe937c59f7f85e` | 28 in order: all 28 published (`complete`) |
| [`0.16.1-void.unified35-20261205`](releases/0.16.1-void.unified35-20261205/) | the six iPLAYCAFE and brand feedback portals on 2026-12-05 | `v0.16.1` (`main`) at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` | 28 in order: all 28 published (`complete`) |
| [`0.16.1-void.unified34-20261201`](releases/0.16.1-void.unified34-20261201/) | all six iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `fb-gsc.iplaycafe.dev`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`, `feedback.iplaycafe.app`) on 2026-12-01 (complete by 15:01Z) | `v0.16.1` (`main`) at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` | 23 in order: all 23 published (`complete`) |
| [`0.16.1-void.unified33-20261201`](releases/0.16.1-void.unified33-20261201/) | all six iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `fb-gsc.iplaycafe.dev`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`, `feedback.iplaycafe.app`) on 2026-12-01 (complete by 07:53Z) | `v0.16.1` (`main`) at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` | 20 in order: all 20 published (`complete`) |
| [`0.16.1-void.unified32-20261201`](releases/0.16.1-void.unified32-20261201/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-30 (18:26Z to 18:48Z) | `v0.16.1` (`main`) at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` | 19 in order: all 19 published (`complete`) |
| [`0.16.1-void.unified31-20261130`](releases/0.16.1-void.unified31-20261130/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-30 (02:59Z to 03:14Z) | `v0.16.1` (`main`) at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` | 18 in order: all 18 published (`complete`) |
| [`0.16.1-void.unified30-20261130`](releases/0.16.1-void.unified30-20261130/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-30 (02:05Z to 02:21Z) | `v0.16.1` (`main`) at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` | 17 in order: all 17 published (`complete`) |
| [`0.16.1-void.unified29-20261129`](releases/0.16.1-void.unified29-20261129/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-29 (08:13Z to 08:31Z) | `v0.16.1` (`main`) at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` | 16 in order: all 16 published (`complete`) |
| [`0.16.1-void.unified28-20261129`](releases/0.16.1-void.unified28-20261129/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-29 | `v0.16.1` (`main`) at `02fc3c8a665ccdc70702df4ce106cfb515519b0c` | 15 in order: all 15 published (`complete`) |
| [`0.16.1-void.unified27-20261127`](releases/0.16.1-void.unified27-20261127/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-27 (09:21Z to 09:43Z) | `v0.16.1` at `4f73e31823499db8626569369cff016d56be80c6` | 16 in order: all 16 published (`complete`) |
| [`0.16.1-void.unified26-20261127`](releases/0.16.1-void.unified26-20261127/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-27 (07:54Z to 08:38Z) | `v0.16.1` at `4f73e31823499db8626569369cff016d56be80c6` | 15 in order: all 15 published (`complete`) |
| [`0.16.1-void.unified25-20261126`](releases/0.16.1-void.unified25-20261126/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-26 | `v0.16.1` at `4f73e31823499db8626569369cff016d56be80c6` | 14 in order: all 14 published (`complete`) |
| [`0.16.1-void.unified24-20261125`](releases/0.16.1-void.unified24-20261125/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.rerolla.store`, `feedback.qcaddy.app`, `feedback.paikaan.app`) from 2026-11-24 20:11Z | `v0.16.1` at `4f73e31823499db8626569369cff016d56be80c6` | 14 in order: all 14 published (`complete`) |
| [`0.16.1-void.unified23-20261124`](releases/0.16.1-void.unified23-20261124/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.paikaan.app`, `feedback.qcaddy.app`, `feedback.rerolla.store`) from 2026-11-24 | `v0.16.1` at `4f73e31823499db8626569369cff016d56be80c6` | 13 in order: all 13 published (`complete`) |
| [`0.16.0-void.unified22-20261124`](releases/0.16.0-void.unified22-20261124/) | the iPLAYCAFE feedback portal (`feedback.iplaycafe.app`), 2026-11-24 10:21Z to 12:20Z only | `v0.16.0` at `8547f2bdadb8d2d584afec1e5faf87a4427218fc` | 12 in order: all 12 published (`complete`) |
| [`0.15.0-void.unified21b-20261123`](releases/0.15.0-void.unified21b-20261123/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.paikaan.app`, `feedback.qcaddy.app`, `feedback.rerolla.store`) | `main` (`v0.15.0+`) at `1b52d2e22f6ce8845c9abbe7b010326d95fdfc0c` | 11 in order: all 11 published (`complete`) |
| [`0.15.0-void.unified21-20261123`](releases/0.15.0-void.unified21-20261123/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.paikaan.app`, `feedback.qcaddy.app`, `feedback.rerolla.store`) | `main` (`v0.15.0+`) at `1b52d2e22f6ce8845c9abbe7b010326d95fdfc0c` | 10 in order: all 10 published (`complete`) |
| [`0.15.0-void.unified20-20261121`](releases/0.15.0-void.unified20-20261121/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.paikaan.app`, `feedback.qcaddy.app`, `feedback.rerolla.store`) | `main` (`v0.15.0+`) at `793c11db6413478308d5d5030b221513a15b7289` | 9 in order: all 9 published (`complete`) |
| [`0.15.0-void.unified19-20261119`](releases/0.15.0-void.unified19-20261119/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.paikaan.app`, `feedback.qcaddy.app`, `feedback.rerolla.store`) | `main` (`v0.15.0+`) at `12379251837d47a67d8a4b389370602e826c07f9` | 9 in order: all 9 published (`complete`) |
| [`0.15.0-void.unified18-20261116`](releases/0.15.0-void.unified18-20261116/) | all five iPLAYCAFE and brand feedback portals (`feedback.iplaycafe.dev`, `feedback.iplaycafe.app`, `feedback.paikaan.app`, `feedback.qcaddy.app`, `feedback.rerolla.store`) | `v0.15.0` at `fe575ec7e4fdbdc506c37581f63f6f6fe0fa8d70` | 9 in order: all 9 published (`complete`) |
| [`0.14.1-void.serving.20261025p-u1`](releases/0.14.1-void.serving.20261025p-u1/) | the iPLAYCAFE feedback portal (`feedback.iplaycafe.dev`) | `v0.14.1` at `965e713431a3da83dd7caa63639c27dd064bea5d` | 18 in order: all 18 published (`complete`) |
| [`0.14.1-native.18`](releases/0.14.1-native.18/) | the brand feedback portals (PaiKaan, qcaddy, rerolla) | `v0.14.1` at `965e713431a3da83dd7caa63639c27dd064bea5d` | 23 in order: all 23 published (`complete`) |

Each `releases/<release>/` directory holds:

- `release.json`: the upstream repository, tag and commit, the sha256 of upstream's `bun.lock`
  (no patch changes it), the Bun version and the digest-pinned build and runtime base images,
  the digest of the image that was served, and one row per patch (order, file, sha256, a
  one-line summary, and whether it is published or withheld).
- `series`: the patch order that `apply.sh` follows.
- `patches/`: the patch files, byte-for-byte the files used for the served build.
- `post-apply.py` and `locales-overlay.json` (from `unified46` on): the last step after the patches,
  for translations and generated lists.
- `README.md` (newer releases): what is new in the release.
- `SHA256SUMS`: checksums of the files in the directory.

## Rebuilding

You need `git`, a POSIX shell with `sha256sum`, Python 3 (for releases with a `post-apply.py`), and Docker.

```sh
sh apply.sh 0.18.0-ipc.unified57-20261230 ./quackback-unified57
cd ./quackback-unified57
docker build --file apps/web/Dockerfile --tag quackback:0.18.0-ipc.unified57-20261230 .
```

`apply.sh` checks the release's `SHA256SUMS`, clones upstream Quackback, checks out the exact
commit, confirms that `bun.lock` matches, then applies each patch with `git apply --check` and
`git apply`, in the order of `series`, and runs `post-apply.py` when the release has one. The patched tree is built with upstream's own
`apps/web/Dockerfile`; the first patch of every release pins that Dockerfile's `oven/bun` base
images by digest, so the build does not depend on a floating tag. Dependencies install from the
unchanged upstream `bun.lock` (`bun install --frozen-lockfile` inside the Dockerfile).

You can do the same by hand: `git checkout --detach <commit>`, then `git apply` each file in
`series` order, then run `python3 post-apply.py <source folder>` if the release has that file. Lines
that start with `# ` are comments.

The patches touch the web app (`apps/web`), the database package (`packages/db`, including new
migrations), the email package (`packages/email`) and the embeddable widget SDK
(`packages/widget`). Configuration that differs per deployment (domains, credentials, storage
buckets, email transport settings) is supplied at runtime through environment variables and is
not part of the source.

## Withheld patches

Some patches fixed security weaknesses that were reported privately to the Quackback maintainers on `2026-11-02`, and were previously withheld here under a 30-day coordinated disclosure window (`#WITHHELD <file> sha256=<hex>` in `series` and `"status": "withheld"` in `release.json`). On `2026-12-02` (at the end of that 30-day window), all 58 withheld patches across all 20 listed releases were published byte-for-byte with matching SHA-256 digests, so every release in this repository now sets `"complete": true` and reconstructs the complete served source via `apply.sh`.

## Adding a release (maintainers)

1. Copy the folder of the newest release to `releases/<new release>/`. Never change or remove a
   published release: each one is the source of a program that people used.
2. Set the upstream commit and the sha256 of its `bun.lock` in `release.json`, change the patches,
   and keep `release.json`, `series` and `README.md` of the folder in step with them.
3. Write `SHA256SUMS` last. A later change of any file in the folder needs a new line there too, or
   `apply.sh` refuses the release.
4. Run `sh apply.sh <new release> <new directory>`; it must end with `source ready`.
5. Add the row to the table above. When the portals serve the release, correct "Served at".

## Scope

This repository covers the Quackback program only. The hosting platform that runs the
container, and the separate services that Quackback talks to over the network (such as the
email relay), are separate programs and are not derived from Quackback.

## License

Quackback is licensed under AGPL-3.0, and so are the patches in this repository; see
[`LICENSE`](LICENSE). Quackback is a trademark of its owners; this repository is not affiliated
with or endorsed by them.

## Questions

Open an issue in this repository to ask about the source of a release that is not listed here.
