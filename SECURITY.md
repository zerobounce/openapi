# Security Policy

## Reporting a Vulnerability

If you think you've found a security issue, please report it privately instead of opening a public issue.

**Email:** integrations@zerobounce.net (use a subject like `[openapi] Security`).

We'll look into reports as we can. If the issue is in the ZeroBounce API or service rather than this specification, we may forward it to the right team.

## Supported Versions

We fix the current state of `main`. Fetch the latest `openapi.yaml` to pick up fixes.

## Tips for Using This Specification

* The spec never contains a key. Supply your ZeroBounce API key (and, for Warmup, your team's Warmup API key) at runtime, from an environment variable or a secret store.
* Most main-host `GET` requests carry `api_key` in the query string, so it can end up in proxy, client and server logs. Where an endpoint also accepts a `POST` form body (for example `/validate` and `/scoring`), prefer it.
* The Inbox Placement Tester takes the key in an `Authorization: Bearer` header and Warmup in an `API-Key` header; do not move them into query strings.
* Generated clients should not follow redirects automatically for requests that carry a key.

Thanks for helping keep things secure.
