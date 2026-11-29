# ZeroBounce OpenAPI specification

An [OpenAPI 3.0](https://spec.openapis.org/oas/v3.0.3) description of the ZeroBounce API:
[`openapi.yaml`](openapi.yaml).

It covers 81 operations on 67 paths:

| Area | Operations |
|---|---|
| Account (credits, API usage) | 4 |
| Email validation (single, batch) | 3 |
| AI scoring, activity data, email finder and domain search | 6 |
| Filters (allow and block rules) | 4 |
| Bulk validation, AI scoring, email finder, domain search | 16 |
| List evaluator | 3 |
| Amazon S3 and SFTP jobs | 11 |
| Inbox Placement Tester | 8 |
| Warmup | 26 |

The single-email, usage and filter-list endpoints accept both `GET` and a form `POST`; both are
listed.

## Use it

- **Read it:** open the raw file in [Swagger Editor](https://editor.swagger.io/), or preview it
  locally with `npx @redocly/cli preview-docs openapi.yaml`.
- **Generate a client:** feed it to [OpenAPI Generator](https://openapi-generator.tech/) or any
  OpenAPI 3.0 tool. ZeroBounce also maintains [official SDKs](https://www.zerobounce.net/docs/)
  that handle the quirks below for you.
- **Import it** into Postman, Insomnia, Bruno or another API client. A ready-made
  [Postman collection](https://github.com/zerobounce/postman-v2) also exists.

To get an API key you need a [ZeroBounce account](https://www.zerobounce.net/). The
[sandbox addresses](https://www.zerobounce.net/docs/email-validation-api-quickstart/v2-sandbox-mode),
such as `valid@example.com`, validate without using credits.

## Things the spec captures

The ZeroBounce API is not uniform, and the spec says so rather than smoothing it over:

- **Three hosts.** `api.zerobounce.net` (with `api-us` and `api-eu` regions) for single email,
  batch and filters; `bulkapi.zerobounce.net` for bulk jobs, the list evaluator, S3, SFTP and the
  Inbox Placement Tester; `warmup-api.zerobounce.net` for Warmup. Operations off the main host
  carry their own `servers` entry.
- **Three ways to authenticate.** `api_key` as a query parameter or form field; a Bearer token for
  the Inbox Placement Tester; an `API-Key` header with a separate Warmup key. OpenAPI security
  schemes cannot describe a key inside a request body, so form and JSON `POST`s list `api_key` in
  their body schema.
- **Errors with HTTP 200.** A bad key, an empty balance or a missing file often comes back as
  HTTP 200 with an error body, whose property differs by endpoint (`error`, `Error`, `Message`,
  `message`, `error_message`, `Credits: -1`). Each operation's `200` response lists the shapes it
  can return. Cloudflare may answer an obviously bogus key or value with an HTML `403`.
- **Types as sent.** `Credits` and `domain_age_days` are strings holding numbers, `mx_found` is
  the string `"true"`/`"false"`, `processed_at` is `YYYY-MM-DD HH:MM:SS.fff` rather than ISO 8601,
  and the list evaluator paths end in a slash.

## Power Platform connector

[`power-platform/`](power-platform) holds a Swagger 2.0 connector for Power Automate, Power Apps,
Logic Apps and Copilot Studio, in the layout Microsoft's
[connector repository](https://github.com/microsoft/PowerPlatformConnectors) uses:
`apiDefinition.swagger.json`, `apiProperties.json` and `readme.md`. It covers the seven main-host
operations that accept the key as a query parameter (credits, usage, validate, AI score, activity
data, email finder and domain search, and listing filters); its readme explains what is left out
and why. Edit `power-platform/build.py` and run it to regenerate the JSON; CI checks they match.

## How it was checked

- Built from the public [API documentation](https://www.zerobounce.net/docs/), the
  [Postman collection](https://github.com/zerobounce/postman-v2) and the official SDKs. Where they
  disagree, the spec follows the behaviour the SDKs verified against the live API, and the
  operation's description says what differs.
- Linted with [Redocly CLI](https://redocly.com/docs/cli/) (see [`redocly.yaml`](redocly.yaml)).
- Checked against the live API in November 2026: 45 answers from calls that use no credits
  (sandbox validations, account reads, bulk status and delete calls with unknown file IDs,
  Inbox Placement and Warmup reads, and their error cases) all validate against the spec's
  response schemas.

Calls that use credits or change account data (uploads, finder searches, creating tests or
Warmup accounts) were not made; for those the spec relies on the documentation and the SDKs.
Some response bodies are not documented anywhere (for example parts of Warmup statistics and
Inbox Placement results); the spec marks those as undocumented JSON rather than guessing fields.

## Contributing

Corrections are welcome, especially a sanitized real response that differs from the spec. See
[CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Never post an API key or real
email addresses.

## License

MIT. See [LICENSE](LICENSE).
