# Contributing to the ZeroBounce OpenAPI specification

Thank you for your interest in contributing. This document explains how to get set up and submit changes.

## Code of Conduct

By participating in this project, you agree to uphold our [Code of Conduct](CODE_OF_CONDUCT.md).

## Getting Started

The specification is a single file, `openapi.yaml` (OpenAPI 3.0). CI lints it:

```bash
npx @redocly/cli@2.78.0 lint openapi.yaml
```

## How to Contribute

### Reporting Bugs

Open an [issue](https://github.com/zerobounce/openapi/issues) and include:

* The endpoint (method and path)
* What the spec says vs what the API actually returns or accepts
* A sanitized request and response, if you have one

Never paste an API key, a real email address, or a raw API response that contains one into an issue. The sandbox addresses (for example `valid@example.com`) are safe to use.

### Submitting Changes

1. **Fork** the repository and create a branch from `main`.
2. **Make your changes** to `openapi.yaml`. Describe behaviour the API actually has; where it differs from the public docs, say so in the operation's `description`.
3. **Lint** with the command above.
4. **Commit** with a clear message (e.g. `Add X`, `Fix Y`).
5. **Push** your branch and open a **Pull Request**. Explain what changed and why, and link any related issues.

Maintainers will review and may request changes. Once approved, your PR can be merged.

## Questions

* [ZeroBounce API docs](https://www.zerobounce.net/docs/)
* [Project homepage](https://zerobounce.net)
* Contact: **integrations@zerobounce.net**

Thanks for contributing.
