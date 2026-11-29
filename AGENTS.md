# AGENTS.md

Guidance for AI coding agents working in this repository.

## Project

An OpenAPI 3.0 description of the ZeroBounce API: the main validation API, the bulk API, the
Inbox Placement Tester and Warmup. Users and tools read `openapi.yaml` from `main`.

## Layout

- `openapi.yaml`: the specification (one file).
- `redocly.yaml`: lint configuration.
- `README.md`: what the spec covers and how it was checked.

## Commands

```bash
npx @redocly/cli@2.78.0 lint openapi.yaml
```

## Conventions

- **Describe the API as it behaves.** Where the public docs, the Postman collection and the SDKs
  disagree, follow what was verified against the live API, and say in the operation's
  `description` what differs. Do not invent fields: a body nobody has documented or observed is
  `UndocumentedJson`.
- **Never commit a key, a real email address or a raw account response.** Examples use the
  sandbox addresses (`valid@example.com` and the like) and `example.com` domains.
- **Live checks spend nothing.** Use sandbox addresses, read-only calls and unknown file IDs. Do
  not upload files, run finder searches, create Inbox Placement tests or change Warmup accounts to
  test the spec.
- **Keep the quirks.** Errors on HTTP 200 (as `anyOf` with the success schema where they overlap),
  string-typed numbers, the trailing slash on the list evaluator paths, and per-path `servers` for
  the bulk and Warmup hosts are deliberate.
- **Only the main host is regional** (`api`, `api-us`, `api-eu`). The bulk and Warmup hosts have
  no regional variants.

## Changelog and releases

There is no `CHANGELOG.md` and no registry. `info.version` tracks the API (2.x); bump the minor
or patch part for spec changes only when a maintainer asks.
