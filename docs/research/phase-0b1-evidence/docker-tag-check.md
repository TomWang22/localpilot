# Docker tag check for OpenClaw 2026.12.21

**Observed:** 2026-12-25 America/New_York  
**Method:** public registry metadata. No image was pulled.

## Docker Hub

- Tag endpoint `https://hub.docker.com/v2/repositories/openclaw/openclaw/tags/2026.12.21/` returned HTTP 404.
- Name search `https://hub.docker.com/v2/repositories/openclaw/openclaw/tags?name=2026.12.21&page_size=100` returned 27 tags.
- Every returned tag was a `2026.12.21-beta.1`, `2026.12.21-beta.2`, or `2026.12.21-beta.3` variant.
- Exact tags `2026.12.21`, `2026.12.21-slim`, and `2026.12.21-browser` were absent.

Returned tag names:

```text
2026.12.21-beta.1
2026.12.21-beta.1-amd64
2026.12.21-beta.1-arm64
2026.12.21-beta.1-browser
2026.12.21-beta.1-browser-amd64
2026.12.21-beta.1-browser-arm64
2026.12.21-beta.1-slim
2026.12.21-beta.1-slim-amd64
2026.12.21-beta.1-slim-arm64
2026.12.21-beta.2
2026.12.21-beta.2-amd64
2026.12.21-beta.2-arm64
2026.12.21-beta.2-browser
2026.12.21-beta.2-browser-amd64
2026.12.21-beta.2-browser-arm64
2026.12.21-beta.2-slim
2026.12.21-beta.2-slim-amd64
2026.12.21-beta.2-slim-arm64
2026.12.21-beta.3
2026.12.21-beta.3-amd64
2026.12.21-beta.3-arm64
2026.12.21-beta.3-browser
2026.12.21-beta.3-browser-amd64
2026.12.21-beta.3-browser-arm64
2026.12.21-beta.3-slim
2026.12.21-beta.3-slim-amd64
2026.12.21-beta.3-slim-arm64
```

The first page of recently updated Docker Hub tags included `latest`, `2026.11.35`, and `2026.12.24-beta.1`. `latest` is a moving tag and is outside the pinned evaluation target.

## GHCR

Unauthenticated `https://ghcr.io/v2/openclaw/openclaw/tags/list` returned HTTP 401. The public GitHub package page listed recent tags for `2026.11.35`. That page is an incomplete tag inventory. GHCR availability of a stable `2026.12.21` image remains unverified.

## Consequence

The stable tag `2026.12.21` was not found on Docker Hub. GHCR availability of that stable image remains incompletely verified. Beta images and moving tags are outside this evaluation. Docker evaluation stays deferred.
