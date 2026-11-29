# ZeroBounce

ZeroBounce validates email addresses so you send only to safe ones. This connector checks an
address's status, gets its AI score and activity data, finds a person's email address or a
domain's address format, and reports your credits, usage and filter rules.

## Publisher: ZeroBounce

## Prerequisites

A [ZeroBounce account](https://www.zerobounce.net/) and its API key. Validation, scoring, activity
data and email finder calls use credits from the account; checking credits, usage and filters is
free. The sandbox addresses such as `valid@example.com` validate without using credits.

## Supported Operations

### Get credit balance
Returns the credits left on the account. `-1` means the API key is invalid.

### Get usage
Returns how many validations the account ran in a date range, counted by status and sub-status.

### Validate an email address
Checks whether an address is safe to send to and returns its status (`valid`, `invalid`,
`catch-all`, `unknown`, `spamtrap`, `abuse` or `do_not_mail`), sub-status and details. Optional:
the sign-up IP address, a timeout (3 to 60 seconds), activity data, Verify+ and domain information.
Unknown results do not use a credit.

### Get an AI score
Returns an AI quality score for an address.

### Get activity data
Returns whether an address has been seen active recently, and since when.

### Find an email address or domain format
With a person's name and a domain or company, finds their address. With only a domain or company,
returns the address formats used there. A successful search uses 20 credits or one subscription
query.

### List filter rules
Returns the account's allow and block rules.

## Obtaining Credentials

Sign in to ZeroBounce, open **API** in the dashboard, and copy your API key (or create one). Paste
it into the **API Key** field when you create the connection. The key is sent as the `api_key`
query parameter.

## Getting Started

1. Create a connection with your API key.
2. Add **Validate an email address** to a flow and pass the address from your trigger, such as a
   new form response or CRM contact.
3. Branch on **Status**: keep `valid` addresses, and drop or review the others.

## Known Issues and Limitations

- **Errors can come back as success.** An invalid key or an empty balance is answered with HTTP 200:
  **Validate an email address**, **Get an AI score**, **Get activity data** and **Get usage** fill
  the **Error** field, **Find an email address or domain format** fills **Message**, and
  **Get credit balance** returns `-1`. Check those fields in your flow.
- **Main API host only.** The connector calls `api.zerobounce.net`. Batch validation, filter
  changes, bulk file jobs, the list evaluator, Amazon S3 and SFTP jobs, the Inbox Placement Tester
  and Warmup are not included: batch validation and filter changes need the key in the request body,
  and the others use other hosts or keys. Use the
  [ZeroBounce API](https://www.zerobounce.net/docs/) directly for those.
- **Text values.** **MX Found** is the text `true` or `false`, and **Credits** and
  **Domain Age Days** are numbers sent as text.
- Validation usually takes 1 to 5 seconds and at most about 30; set **Timeout** to limit it.

## Frequently Asked Questions

### Do sandbox addresses use credits?
No. Addresses such as `valid@example.com`, `invalid@example.com` and `catch_all@example.com` return
fixed results without using credits. See the
[sandbox list](https://www.zerobounce.net/docs/email-validation-api-quickstart/v2-sandbox-mode).

### Where is the full API described?
In the [ZeroBounce OpenAPI specification](https://github.com/zerobounce/openapi) and the
[API documentation](https://www.zerobounce.net/docs/).

## Deployment Instructions

Deploy it as a custom connector with the
[Power Platform connectors CLI](https://learn.microsoft.com/en-us/connectors/custom-connectors/paconn-cli):

```bash
paconn login
paconn create --api-def apiDefinition.swagger.json --api-prop apiProperties.json
```

Then create a connection with your ZeroBounce API key.
