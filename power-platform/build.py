"""Generate the Power Platform connector definition (Swagger 2.0) for the ZeroBounce main API.

Run from the repository root:  python3 power-platform/build.py
It writes power-platform/apiDefinition.swagger.json. Edit this script, not the JSON.

The connector covers the main host (api.zerobounce.net) only: a certified connector has one host.
Every operation here accepts the key as the `api_key` query parameter, which is how a Power
Platform API-key connection sends it. Batch validation and filter add/delete need the key in the
request body, so they are left out (see readme.md).
"""
import json
import pathlib

OUT = pathlib.Path(__file__).with_name("apiDefinition.swagger.json")


def prop(kind, title, description, **extra):
    p = {"type": kind, "title": title, "description": description}
    p.update(extra)
    return p


def s(title, description, **extra):
    return prop("string", title, description, **extra)


def i(title, description, **extra):
    return prop("integer", title, description, format="int32", **extra)


def b(title, description, **extra):
    return prop("boolean", title, description, **extra)


def qparam(name, summary, description, kind="string", required=False, visibility=None, **extra):
    p = {
        "name": name,
        "in": "query",
        "required": required,
        "type": kind,
        "x-ms-summary": summary,
        "description": description,
    }
    if visibility:
        p["x-ms-visibility"] = visibility
    p.update(extra)
    return p


EMAIL = qparam("email", "Email", "The email address to check.", required=True, visibility="important")

VALIDATE_RESULT = {
    "type": "object",
    "properties": {
        "address": s("Address", "The email address that was validated."),
        "status": s("Status", "The result: valid, invalid, catch-all, unknown, spamtrap, abuse or do_not_mail."),
        "sub_status": s("Sub-status", "More detail on the status, such as mailbox_not_found or disposable. Empty when there is none."),
        "account": s("Account", "The part of the address before the @ sign."),
        "domain": s("Domain", "The part of the address after the @ sign."),
        "did_you_mean": s("Did You Mean", "A suggested correction when the address looks like a typo."),
        "domain_age_days": s("Domain Age Days", "The age of the domain in days."),
        "active_in_days": s("Active In Days", "With activity data: the address was active within 30, 60, 90, 180, 365 or 365+ days."),
        "active_first_seen": s("Active First Seen", "With activity data: the date the address was first seen active, as YYYY-MM-DD."),
        "free_email": b("Free Email", "Whether the address is at a free email provider."),
        "mx_found": s("MX Found", "Whether the domain has an MX record, as the text true or false."),
        "mx_record": s("MX Record", "The domain's preferred MX record."),
        "smtp_provider": s("SMTP Provider", "The email provider of the domain."),
        "catchall_domain": b("Catch-All Domain", "Whether the domain accepts mail for any address."),
        "firstname": s("First Name", "The owner's first name, when known."),
        "lastname": s("Last Name", "The owner's last name, when known."),
        "gender": s("Gender", "The owner's gender, when known."),
        "city": s("City", "The city of the IP address, when one was given."),
        "region": s("Region", "The region of the IP address, when one was given."),
        "zipcode": s("Zip Code", "The zip code of the IP address, when one was given."),
        "country": s("Country", "The country of the IP address, when one was given."),
        "processed_at": s("Processed At", "When the address was validated, in UTC, as YYYY-MM-DD HH:MM:SS.fff."),
        "domain_website_exists": s("Domain Website Exists", "With domain information: true, false or unchecked."),
        "domain_registrant_company_name": s("Domain Registrant Company", "With domain information: the company that registered the domain, not_found or unchecked."),
        "domain_detected_services": {
            "type": "object",
            "title": "Domain Detected Services",
            "description": "With domain information: services and integrations detected on the domain, when any.",
            "properties": {
                "integrations": {
                    "type": "array",
                    "title": "Integrations",
                    "description": "Integrations detected on the domain.",
                    "items": {"$ref": "#/definitions/DetectedService"},
                },
                "services": {
                    "type": "array",
                    "title": "Services",
                    "description": "Services detected on the domain.",
                    "items": {"$ref": "#/definitions/DetectedService"},
                },
            },
        },
        "Message": s("Message", "Set instead of a result while a greylist re-check is still running."),
        "error": s("Error", "Set instead of a result when the API key is invalid or the account has no credits left."),
    },
}

ERROR_PROP = s("Error", "Set instead of a result when the API key is invalid or the account has no credits left.")

USAGE_COUNTERS = [
    ("total", "Total", "All validations in the period."),
    ("status_valid", "Valid", "Validations with the status valid."),
    ("status_invalid", "Invalid", "Validations with the status invalid."),
    ("status_catch_all", "Catch-All", "Validations with the status catch-all."),
    ("status_do_not_mail", "Do Not Mail", "Validations with the status do_not_mail."),
    ("status_spamtrap", "Spamtrap", "Validations with the status spamtrap."),
    ("status_unknown", "Unknown", "Validations with the status unknown."),
    ("sub_status_toxic", "Toxic", "Validations with the sub-status toxic."),
    ("sub_status_disposable", "Disposable", "Validations with the sub-status disposable."),
    ("sub_status_role_based", "Role Based", "Validations with the sub-status role_based."),
    ("sub_status_possible_trap", "Possible Trap", "Validations with the sub-status possible_trap."),
    ("sub_status_global_suppression", "Global Suppression", "Validations with the sub-status global_suppression."),
    ("sub_status_timeout_exceeded", "Timeout Exceeded", "Validations with the sub-status timeout_exceeded."),
    ("sub_status_mail_server_temporary_error", "Mail Server Temporary Error", "Validations with the sub-status mail_server_temporary_error."),
    ("sub_status_mail_server_did_not_respond", "Mail Server Did Not Respond", "Validations with the sub-status mail_server_did_not_respond."),
    ("sub_status_greylisted", "Greylisted", "Validations with the sub-status greylisted."),
    ("sub_status_antispam_system", "Antispam System", "Validations with the sub-status antispam_system."),
    ("sub_status_does_not_accept_mail", "Does Not Accept Mail", "Validations with the sub-status does_not_accept_mail."),
    ("sub_status_exception_occurred", "Exception Occurred", "Validations with the sub-status exception_occurred."),
    ("sub_status_failed_syntax_check", "Failed Syntax Check", "Validations with the sub-status failed_syntax_check."),
    ("sub_status_mailbox_not_found", "Mailbox Not Found", "Validations with the sub-status mailbox_not_found."),
    ("sub_status_unroutable_ip_address", "Unroutable IP Address", "Validations with the sub-status unroutable_ip_address."),
    ("sub_status_possible_typo", "Possible Typo", "Validations with the sub-status possible_typo."),
    ("sub_status_no_dns_entries", "No DNS Entries", "Validations with the sub-status no_dns_entries."),
    ("sub_status_role_based_catch_all", "Role Based Catch-All", "Validations with the sub-status role_based_catch_all."),
    ("sub_status_mailbox_quota_exceeded", "Mailbox Quota Exceeded", "Validations with the sub-status mailbox_quota_exceeded."),
    ("sub_status_forcible_disconnect", "Forcible Disconnect", "Validations with the sub-status forcible_disconnect."),
    ("sub_status_failed_smtp_connection", "Failed SMTP Connection", "Validations with the sub-status failed_smtp_connection."),
    ("sub_status_leading_period_removed", "Leading Period Removed", "Validations with the sub-status leading_period_removed."),
    ("sub_status_alias_address", "Alias Address", "Validations with the sub-status alias_address."),
    ("sub_status_mx_forward", "MX Forward", "Validations with the sub-status mx_forward."),
    ("sub_status_alternate", "Alternate", "Validations with the sub-status alternate."),
    ("sub_status_blocked", "Blocked", "Validations with the sub-status blocked."),
    ("sub_status_allowed", "Allowed", "Validations with the sub-status allowed."),
    ("sub_status_accept_all", "Accept All", "Validations with the sub-status accept_all."),
]

USAGE = {
    "type": "object",
    "properties": {
        **{k: i(t, d) for k, t, d in USAGE_COUNTERS},
        "start_date": s("Start Date", "The first day of the period, as M/D/YYYY."),
        "end_date": s("End Date", "The last day of the period, as M/D/YYYY."),
        "error": s("Error", "Set instead of a result when the API key or a date is invalid."),
    },
}

CONFIDENCE = "high, medium, low, unknown or undetermined."
GUESS = {
    "type": "object",
    "properties": {
        "email": s("Email", "The email address found, when names were given."),
        "email_confidence": s("Email Confidence", "How confident the result is: " + CONFIDENCE),
        "domain": s("Domain", "The domain searched."),
        "company_name": s("Company Name", "The company that owns the domain."),
        "format": s("Format", "The domain's most likely address format, such as first.last."),
        "confidence": s("Confidence", "How confident the format is: " + CONFIDENCE),
        "did_you_mean": s("Did You Mean", "A suggested domain when the one given looks like a typo."),
        "failure_reason": s("Failure Reason", "Why nothing was found, such as NO_DATA_FOR_THIS_DOMAIN. Empty on success."),
        "other_domain_formats": {
            "type": "array",
            "title": "Other Domain Formats",
            "description": "Other address formats used at the domain.",
            "items": {
                "type": "object",
                "properties": {
                    "format": s("Format", "An address format, such as first_last."),
                    "confidence": s("Confidence", "How confident the format is: " + CONFIDENCE),
                },
            },
        },
        "Message": s("Message", "Set instead of a result when the API key is invalid or the account has no credits left."),
    },
}

FILTERS = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "rule": s("Rule", "allow or block."),
            "target": s("Target", "What the rule matches: email, domain, mx or tld."),
            "value": s("Value", "The email address, domain, MX record or top-level domain the rule matches."),
        },
    },
}


def op(operation_id, summary, description, parameters, schema, visibility="important"):
    o = {
        "operationId": operation_id,
        "summary": summary,
        "description": description,
        "x-ms-visibility": visibility,
        "parameters": parameters,
        "responses": {
            "200": {"description": "OK", "schema": schema},
            "default": {"description": "The request failed."},
        },
    }
    return o


def nullable(schema, keep=()):
    """Mark every property except those in `keep` as x-nullable: the API sends null for empty fields."""
    for name, p in schema["properties"].items():
        if name not in keep and p.get("type") != "array":
            p["x-nullable"] = True
    return schema


nullable(VALIDATE_RESULT, keep=("address", "status", "sub_status", "free_email", "mx_found", "processed_at"))
nullable(GUESS)

paths = {
    "/getcredits": {
        "get": op(
            "GetCredits",
            "Get credit balance",
            "Returns the number of credits left on the account. A value of -1 means the API key is invalid.",
            [],
            {
                "type": "object",
                "properties": {
                    "Credits": s("Credits", "Credits left on the account, as a whole number. -1 means the API key is invalid."),
                },
            },
        )
    },
    "/getapiusage": {
        "get": op(
            "GetApiUsage",
            "Get usage",
            "Returns how many validations the account ran in a date range, counted by status and sub-status.",
            [
                qparam("start_date", "Start Date", "The first day of the period, as YYYY-MM-DD.", required=True, visibility="important", format="date"),
                qparam("end_date", "End Date", "The last day of the period, as YYYY-MM-DD.", required=True, visibility="important", format="date"),
            ],
            USAGE,
            visibility="advanced",
        )
    },
    "/validate": {
        "get": op(
            "ValidateEmail",
            "Validate an email address",
            "Checks whether an email address is safe to send to and returns its status, sub-status and details about the address. Unknown results do not use a credit.",
            [
                EMAIL,
                qparam("ip_address", "IP Address", "The IP address the email signed up from, used to add location fields.", visibility="advanced"),
                qparam("timeout", "Timeout", "How many seconds to wait, from 3 to 60. When it runs out the status is unknown.", kind="integer", visibility="advanced", minimum=3, maximum=60, default=30),
                qparam("activity_data", "Activity Data", "Whether to add when the address was last active.", kind="boolean", visibility="advanced"),
                qparam("verify_plus", "Verify Plus", "Whether to use Verify+ for this request, overriding the account setting.", kind="boolean", visibility="advanced"),
                qparam("domain_info", "Domain Information", "Whether to add whether the domain has a website, who registered it, and which services and integrations it uses.", kind="boolean", visibility="advanced"),
                qparam("await", "Await Domain Information", "Only with domain information. Whether to wait for the domain checks, which can add up to about 30 seconds.", kind="boolean", visibility="advanced"),
            ],
            VALIDATE_RESULT,
        )
    },
    "/scoring": {
        "get": op(
            "ScoreEmail",
            "Get an AI score",
            "Returns an AI quality score for an email address, based on how the address behaves across the ZeroBounce network.",
            [EMAIL],
            {
                "type": "object",
                "properties": {
                    "email": s("Email", "The email address that was scored."),
                    "score": i("Score", "The AI score. Higher scores mean a better address."),
                    "error": ERROR_PROP,
                },
            },
        )
    },
    "/activity": {
        "get": op(
            "GetActivityData",
            "Get activity data",
            "Returns whether an email address has been seen active recently, and since when.",
            [EMAIL],
            {
                "type": "object",
                "properties": {
                    "found": b("Found", "Whether activity was found for the address."),
                    "active_in_days": s("Active In Days", "The address was active within 30, 60, 90, 180, 365 or 365+ days. Empty when not found.", **{"x-nullable": True}),
                    "active_first_seen": s("Active First Seen", "The date the address was first seen active, as YYYY-MM-DD. Empty when not found.", **{"x-nullable": True}),
                    "error": ERROR_PROP,
                },
            },
        )
    },
    "/guessformat": {
        "get": op(
            "FindEmail",
            "Find an email address or domain format",
            "With a person's name and a domain or company, finds their email address. With only a domain or company, returns the address formats used there. A successful search uses 20 credits or one subscription query.",
            [
                qparam("domain", "Domain", "The email domain, such as example.com. Give this or the company name.", visibility="important"),
                qparam("company_name", "Company Name", "The company name. Give this or the domain.", visibility="important"),
                qparam("first_name", "First Name", "The person's first name. Leave the names empty to get the domain's formats.", visibility="important"),
                qparam("middle_name", "Middle Name", "The person's middle name.", visibility="advanced"),
                qparam("last_name", "Last Name", "The person's last name.", visibility="important"),
            ],
            GUESS,
        )
    },
    "/filters/list": {
        "get": op(
            "ListFilters",
            "List filter rules",
            "Returns the account's allow and block rules, which change validation results for matching addresses.",
            [],
            FILTERS,
            visibility="advanced",
        )
    },
}

definition = {
    "swagger": "2.0",
    "info": {
        "title": "ZeroBounce",
        "description": "ZeroBounce validates email addresses so you send only to safe ones. Check an address, get its AI score and activity data, find a person's email address or a domain's address format, and check your credits and usage.",
        "version": "1.0",
        "contact": {
            "name": "ZeroBounce Integrations",
            "url": "https://www.zerobounce.net/docs/",
            "email": "integrations@zerobounce.net",
        },
    },
    "host": "api.zerobounce.net",
    "basePath": "/v2",
    "schemes": ["https"],
    "consumes": [],
    "produces": ["application/json"],
    "paths": paths,
    "definitions": {
        "DetectedService": {
            "type": "object",
            "properties": {
                "name": s("Name", "The service name."),
                "key": s("Key", "The service identifier."),
                "category": s("Category", "The kind of service."),
            },
        }
    },
    "parameters": {},
    "responses": {},
    "securityDefinitions": {"api_key": {"type": "apiKey", "in": "query", "name": "api_key"}},
    "security": [{"api_key": []}],
    "tags": [],
    "x-ms-connector-metadata": [
        {"propertyName": "Website", "propertyValue": "https://www.zerobounce.net/"},
        {"propertyName": "Privacy policy", "propertyValue": "https://www.zerobounce.net/privacy-policy"},
        {"propertyName": "Categories", "propertyValue": "Data;Marketing;Sales and CRM"},
    ],
}

OUT.write_text(json.dumps(definition, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {OUT} with {sum(len(v) for v in paths.values())} operations")
