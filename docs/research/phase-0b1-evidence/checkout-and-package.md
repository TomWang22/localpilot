# Checkout and package verification

**Observed:** 2026-12-25 20:18 America/New_York  
**Method:** local git and package inspection, plus npm registry metadata. No install was executed.

## Local checkout

Commands:

```bash
git -C /Users/tom/localpilot-upstream/openclaw rev-parse HEAD
git -C /Users/tom/localpilot-upstream/openclaw describe --tags --exact-match HEAD
git -C /Users/tom/localpilot-upstream/openclaw status -sb
git -C /Users/tom/localpilot-upstream/openclaw log -1 --format='%H%n%s%n%ci'
```

Observed:

| Field | Value |
| --- | --- |
| Path | `/Users/tom/localpilot-upstream/openclaw` |
| HEAD | `65b513ad40242d1357f02104f3d2a30d1681f6d6` |
| Exact tag | `v2026.12.21` |
| Branch state | detached HEAD |
| Working tree | clean |
| Commit subject | `docs(release): refresh 12.21 audit after FRV 6 repairs` |
| Commit time | 2026-12-25 07:14:20 +0000 |

`package.json` observed locally:

| Field | Value |
| --- | --- |
| name | `openclaw` |
| version | `2026.12.21` |
| license | `MIT` |
| engines.node | `>=24.16.0 <25 \|\| >=26.1.0` |
| packageManager | `pnpm@12.15.0` with integrity suffix |
| bin | `openclaw.mjs` |
| preinstall | `node scripts/preinstall-package-manager-warning.mjs` |
| postinstall | `node scripts/postinstall-bundled-plugins.mjs` |
| prepare | `node scripts/prepare-git-hooks.mjs` |
| pnpm-lock.yaml | present |
| node_modules | absent |
| dist | absent |

## npm registry

Source: [openclaw 2026.12.21 on npm](https://registry.npmjs.org/openclaw/2026.12.21)

| Field | Value |
| --- | --- |
| version | `2026.12.21` |
| license | `MIT` |
| engines.node | `>=24.16.0 <25 \|\| >=26.1.0` |
| tarball | `https://registry.npmjs.org/openclaw/-/openclaw-2026.12.21.tgz` |
| shasum | `be0c9936c40226d55c8ea4527aa6b6f53fe4909e` |
| integrity | `sha512-+Yx0FFD8/CSCXBvWAU6N4GCFBD1w7L0tQYNkcWv0u7vsW2CzVFXrcsRVI7HdeLxSYA4rhm/M/apg41J0r+bCjQ==` |
| unpackedSize | 256394632 bytes |
| fileCount | 20901 |
| dependencies | 76 |
| optionalDependencies | 91 |
| lifecycle | same preinstall and postinstall scripts as the checkout |
| deprecated | none recorded |

[npm latest](https://registry.npmjs.org/openclaw/latest) also resolved to `2026.12.21` at verification time. The evaluation remains pinned to that version even if a newer release appears later.

At inventory time, the published tarball was not downloaded. Integrity was compared as registry metadata against the Phase 0A record. The later approved install recorded the same integrity in `runtime/package-lock.json`.
