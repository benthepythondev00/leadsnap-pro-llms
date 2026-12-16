#!/usr/bin/env python3
"""Validate the LeadSnap Pro Lifetime License llms.txt and Markdown twin bundle.

Usage:
    python3 scripts/verify.py --check   validate committed files (default)
    python3 scripts/verify.py --write   rebuild llms-full.txt from the Markdown twins
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/benthepythondev00/leadsnap-pro-llms"
RAW_BASE = "https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main"
GUMROAD_URL = "https://benthepythondev.gumroad.com/l/qvbpox"
CWS_URL = "https://chromewebstore.google.com/detail/leadsnap-lead-capture-sim/gbcdideigiiielaaiddamlbdomncabfk"
AMO_URL = "https://addons.mozilla.org/en-US/firefox/addon/leadsnap-lead-capture-crm-for-/"
AMO_API_URL = "https://addons.mozilla.org/api/v5/addons/search/?q=leadsnap"
LANDING_URL = "https://benthepythondev00.github.io/leadsnap-extension/"
GUIDE_URL = LANDING_URL + "no-crm-lead-capture/"
PRIVACY_URL = LANDING_URL + "#privacy"
OPERATOR_PRIVACY_URL = "https://listingrail.com/privacy/?ext=leadsnap"
SUITE_REPO_URL = "https://github.com/benthepythondev00/chrome-extensions-llms"
COVER_URL = "https://public-files.gumroad.com/t3s9q5my0wj9b8g17auyt4u1ehm8"
STRIPE_ONCE_URL = "https://buy.stripe.com/fZueVf2TieAx3um2A89AA09"
STRIPE_MONTH_URL = "https://buy.stripe.com/9B66oJ2Ti2RP3umeiQ9AA08"
STRIPE_BUNDLE_URL = "https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z"
SNAPSHOT_DATE = "2026-12-16"
TWINS = (
    "overview.md",
    "pricing.md",
    "activation-and-license.md",
    "features.md",
    "privacy-and-permissions.md",
    "mor-and-vat-invoices.md",
    "comparison.md",
    "quickstart.md",
    "faq.md",
)
TWIN_FOOTER = f"Snapshot: {SNAPSHOT_DATE} (Gumroad listing qvbpox)"
TEXT_SUFFIXES = {".md", ".txt", ".json", ".py"}
FORBIDDEN_TEXT = (
    "leadsnap.io",
    "146-59-68-85",
    "TODO",
    "TBD",
    "lorem ipsum",
    "delve",
    "tapestry",
    "it's worth noting",
    "moreover,",
    "furthermore,",
    "game-changer",
    "unlock the power",
    "seamlessly",
)
URL_RE = re.compile(r"https://[A-Za-z0-9.-]+[^\s)\"'<>\]\[]*")


def load_catalog() -> dict:
    return json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))


def load_schema() -> dict:
    return json.loads((ROOT / "schema.json").read_text(encoding="utf-8"))


def render_full() -> str:
    header = (
        "# LeadSnap Pro Lifetime License: Complete Machine-Readable Reference\n\n"
        f"> Generated from the Markdown twins in this repository. Snapshot: {SNAPSHOT_DATE} "
        f"(Gumroad listing qvbpox). Canonical buyer page: {GUMROAD_URL}.\n\n"
        "---\n\n"
    )
    body = "\n\n---\n\n".join(
        (ROOT / name).read_text(encoding="utf-8").strip() for name in TWINS
    )
    return header + body + "\n"


def _is_allowed_external(url: str) -> bool:
    clean = url.rstrip(".,;:")
    exact = {
        GUMROAD_URL,
        CWS_URL,
        AMO_URL,
        AMO_API_URL,
        LANDING_URL,
        LANDING_URL.rstrip("/"),
        GUIDE_URL,
        PRIVACY_URL,
        OPERATOR_PRIVACY_URL,
        SUITE_REPO_URL,
        SUITE_REPO_URL + ".git",
        COVER_URL,
        STRIPE_ONCE_URL,
        STRIPE_MONTH_URL,
        STRIPE_BUNDLE_URL,
        REPO_URL,
        REPO_URL + ".git",
        RAW_BASE,
        "https://listingrail.com/",
        "https://schema.org",
    }
    if clean in exact:
        return True
    prefixes = (
        GUMROAD_URL + "?",
        GUMROAD_URL + "#",
        LANDING_URL,
        REPO_URL + "/",
        RAW_BASE + "/",
        "https://schema.org/",
    )
    return any(clean.startswith(prefix) for prefix in prefixes)


def collect_errors() -> list[str]:
    errors: list[str] = []

    def require(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    try:
        catalog = load_catalog()
    except Exception as exc:  # noqa: BLE001
        return [f"catalog.json is invalid JSON: {exc}"]

    product = catalog.get("product", {})
    links = catalog.get("links", {})
    pricing = catalog.get("pricing", {})
    features = catalog.get("features", {})
    activation = catalog.get("activation", {})
    privacy = catalog.get("privacy", {})
    files = catalog.get("files", {})
    docs = catalog.get("docs", {})

    require(catalog.get("schema_version") == 1, "catalog schema_version must be 1")
    require(catalog.get("snapshot_date") == SNAPSHOT_DATE, "catalog snapshot_date mismatch")
    require(catalog.get("channel") == "machine_readable_web_llms_txt", "catalog channel mismatch")
    require(
        catalog.get("business_slug") == "secondary-gumroad-storefront-mor-license",
        "catalog business_slug mismatch",
    )
    require(product.get("name") == "LeadSnap Pro Lifetime License", "product name mismatch")
    require(product.get("gumroad_permalink") == "qvbpox", "gumroad permalink must be qvbpox")
    require(
        product.get("chrome_extension_id") == "gbcdideigiiielaaiddamlbdomncabfk",
        "chrome extension id mismatch",
    )
    require(
        product.get("firefox_addon_slug") == "leadsnap-lead-capture-crm-for-",
        "firefox addon slug mismatch",
    )
    require(product.get("chrome_version_observed") == "1.0.12", "chrome version mismatch")
    require(product.get("firefox_version_observed") == "1.0.11", "firefox version mismatch")
    require(product.get("manifest_version") == 3, "manifest version must be 3")
    require(product.get("publisher") == "benthepythondev", "publisher mismatch")
    require(product.get("support_email") == "benthepythondev0@gmail.com", "support email mismatch")
    require(product.get("docs_license") == "MIT", "docs license must be MIT")

    require(links.get("gumroad_listing") == GUMROAD_URL, "gumroad_listing mismatch")
    require(links.get("chrome_web_store") == CWS_URL, "chrome_web_store mismatch")
    require(links.get("firefox_addons") == AMO_URL, "firefox_addons mismatch")
    require(links.get("landing_page") == LANDING_URL, "landing_page mismatch")
    require(links.get("comparison_guide") == GUIDE_URL, "comparison_guide mismatch")
    require(links.get("privacy_policy") == PRIVACY_URL, "privacy_policy mismatch")
    require(links.get("operator_privacy") == OPERATOR_PRIVACY_URL, "operator_privacy mismatch")
    require(links.get("cover_image") == COVER_URL, "cover_image mismatch")
    require(links.get("docs_repo") == REPO_URL, "docs_repo mismatch")
    require(links.get("docs_raw_base") == RAW_BASE, "docs_raw_base mismatch")
    require(links.get("suite_docs_repo") == SUITE_REPO_URL, "suite_docs_repo mismatch")

    require(pricing.get("currency") == "USD", "pricing currency must be USD")
    require(pricing.get("interval") == "one-time", "pricing interval must be one-time")
    require(pricing.get("billing_platform") == "Gumroad", "billing platform must be Gumroad")
    require(pricing.get("subscription") is False, "subscription must be false")
    gumroad = pricing.get("gumroad_lifetime", {})
    require(gumroad.get("price_usd") == 29.0, "Gumroad price must be 29.0")
    require(gumroad.get("status") == "on_sale", "Gumroad status must be on_sale")
    require(gumroad.get("availability") == "InStock", "Gumroad availability must be InStock")
    require(gumroad.get("merchant_of_record") == "Gumroad", "Gumroad MoR must be Gumroad")
    once = pricing.get("direct_stripe_lifetime", {})
    require(once.get("price_usd") == 9.0, "direct Stripe lifetime price must be 9.0")
    require(once.get("url") == STRIPE_ONCE_URL, "direct Stripe lifetime URL mismatch")
    month = pricing.get("direct_stripe_monthly", {})
    require(month.get("price_usd") == 4.99, "direct Stripe monthly price must be 4.99")
    require(month.get("interval") == "month", "direct Stripe monthly interval mismatch")
    require(month.get("url") == STRIPE_MONTH_URL, "direct Stripe monthly URL mismatch")
    bundle = pricing.get("all_extensions_bundle", {})
    require(bundle.get("price_usd") == 49.0, "bundle price must be 49.0")
    require(bundle.get("url") == STRIPE_BUNDLE_URL, "bundle URL mismatch")
    require("LeadSnap" in bundle.get("covers", []), "bundle must cover LeadSnap")
    free = pricing.get("free_tier", {})
    require(free.get("price_usd") == 0.0, "free tier price must be 0.0")
    require(free.get("lead_limit") == 25, "free lead limit must be 25")
    require(free.get("trial_days") == 7, "free trial must be 7 days")
    require(free.get("trial_card_required") is False, "trial must not require a card")
    require(pricing.get("gumroad_recurring_billing_observed") is False, "recurring billing must be false")
    require(pricing.get("gumroad_published_observed") is True, "Gumroad must be published")
    require(
        pricing.get("gumroad_refund_policy_stated_on_listing") is False,
        "refund policy flag must be false",
    )

    for key in ("free", "pro", "capture"):
        require(bool(features.get(key)), f"features.{key} must not be empty")
    pro_text = " ".join(features.get("pro", []))
    for token in ("Unlimited saved leads", "Duplicate finder", "{{first_name}}", "{{company}}", "{{source}}", "Zapier", "Make", "n8n"):
        require(token in pro_text, f"features.pro missing token: {token}")
    require(len(features.get("capture", [])) >= 4, "features.capture needs at least 4 steps")

    require(len(activation.get("steps", [])) >= 4, "activation.steps needs at least 4 steps")
    require(activation.get("product_slug") == "leadsnap", "activation product slug must be leadsnap")
    require("Restore Pro" in activation.get("restore_command", ""), "restore command must mention Restore Pro")

    require(privacy.get("cloud_account_required") is False, "privacy cloud_account_required must be false")
    require(privacy.get("cloud_upload") is False, "privacy cloud_upload must be false")
    require(
        privacy.get("permissions") == ["storage", "contextMenus", "activeTab", "notifications", "alarms"],
        "privacy permissions mismatch",
    )
    require(
        "https://*/*" in privacy.get("optional_host_permissions", []),
        "privacy optional host permissions must include https://*/*",
    )
    require(len(privacy.get("stored_fields", [])) >= 10, "privacy stored_fields too short")
    require(privacy.get("privacy_policy_url") == PRIVACY_URL, "privacy policy URL mismatch")

    comparison = catalog.get("comparison", [])
    require(len(comparison) == 7, "comparison should have 7 rows")
    tools = {row.get("tool"): row for row in comparison}
    for tool in (
        "LeadSnap Pro (Gumroad lifetime)",
        "LeadSnap Pro (direct Stripe)",
        "folkX (folk CRM)",
        "OnePageCRM",
        "Skrapp",
        "Snov.io",
        "Wiza",
    ):
        require(tool in tools, f"comparison missing row: {tool}")
    require("$29 one-time" in tools.get("LeadSnap Pro (Gumroad lifetime)", {}).get("price_cited", ""), "comparison LeadSnap Gumroad price mismatch")
    require("$24/user/month" in tools.get("folkX (folk CRM)", {}).get("price_cited", ""), "comparison folkX price mismatch")

    faq_entries = catalog.get("faq", [])
    require(len(faq_entries) >= 12, "expected at least 12 FAQ entries")
    for entry in faq_entries:
        require(bool(entry.get("question")) and bool(entry.get("answer")), "FAQ entry missing question or answer")
        require(len(entry.get("answer", "")) > 80, "FAQ answer too short")

    pdf = files.get("gumroad_included_pdf", {})
    require(pdf.get("formats") == ["PDF"], "included file format must be PDF")
    require(pdf.get("count") == 1, "included file count must be 1")

    twin_entries = docs.get("twins", [])
    require([entry.get("file") for entry in twin_entries] == list(TWINS), "catalog docs.twins must match TWINS in order")
    for entry in twin_entries:
        require(bool(entry.get("title")), f"missing twin title for {entry.get('file')}")
        require(bool(entry.get("purpose")), f"missing twin purpose for {entry.get('file')}")

    require(bool(catalog.get("sources")), "sources must not be empty")
    require(len(catalog.get("red_lines", [])) >= 5, "red_lines must list at least 5 items")

    # Markdown twins
    twin_texts: dict[str, str] = {}
    for name in TWINS:
        path = ROOT / name
        if not path.is_file():
            errors.append(f"missing twin {name}")
            continue
        text = path.read_text(encoding="utf-8")
        twin_texts[name] = text
        require(text.startswith("# LeadSnap Pro"), f"{name} must start with the product H1")
        require(len(text) >= 700, f"{name} is too short ({len(text)} chars)")
        require(len(re.findall(r"^# ", text, re.M)) == 1, f"{name} must have exactly one H1")
        require("## " in text, f"{name} needs H2 sections")
        require(GUMROAD_URL in text, f"{name} must link the canonical Gumroad listing")
        require(f"{RAW_BASE}/llms.txt" in text, f"{name} must link the agent index")
        require(f"Last verified: {SNAPSHOT_DATE}" in text, f"{name} must include the verification date")
        require(TWIN_FOOTER in text, f"{name} must include the snapshot footer")
        first_lines = [line for line in text.splitlines() if line.strip()][:8]
        require(any(line.startswith("> ") for line in first_lines), f"{name} needs an answer-first blockquote")

    overview = twin_texts.get("overview.md", "")
    for token in ("$29", "Gumroad", "Merchant of Record", "Chrome Web Store", "Firefox Add-ons", "LeadSnap Pro Lifetime License"):
        require(token in overview, f"overview.md missing token: {token}")
    pricing_md = twin_texts.get("pricing.md", "")
    for token in ("$29", "$9", "$4.99", "$49", "25", "one-time", "VAT or sales-tax invoice", "recurring billing disabled"):
        require(token in pricing_md, f"pricing.md missing token: {token}")
    activation_md = twin_texts.get("activation-and-license.md", "")
    for token in ("Restore Pro", "Settings", "checkout email", "Activation & Quick-Start Guide PDF", "leadsnap"):
        require(token in activation_md, f"activation-and-license.md missing token: {token}")
    features_md = twin_texts.get("features.md", "")
    for token in ("Unlimited", "Duplicate finder", "{{first_name}}", "{{company}}", "{{source}}", "Zapier", "Make", "n8n", "1.0.12", "1.0.11", "UTF-8 CSV", "Five-stage pipeline"):
        require(token in features_md, f"features.md missing token: {token}")
    privacy_md = twin_texts.get("privacy-and-permissions.md", "")
    for token in ("chrome.storage.local", "contextMenus", "activeTab", "notifications", "alarms", "optional host permissions", "one-way hashes"):
        require(token in privacy_md, f"privacy-and-permissions.md missing token: {token}")
    mor_md = twin_texts.get("mor-and-vat-invoices.md", "")
    for token in ("$29", "Merchant of Record", "VAT", "sales-tax invoice", "qvbpox", "$9 once or $4.99 per month"):
        require(token in mor_md, f"mor-and-vat-invoices.md missing token: {token}")
    comparison_md = twin_texts.get("comparison.md", "")
    for token in ("folkX", "OnePageCRM", "Skrapp", "Snov.io", "Wiza", "$29", "$288", "$588", "EUR 107.40"):
        require(token in comparison_md, f"comparison.md missing token: {token}")
    quickstart_md = twin_texts.get("quickstart.md", "")
    for token in ("Restore Pro", "Add to LeadSnap", "7-day", "UTF-8 CSV", "JSON", "Settings", "Gumroad"):
        require(token in quickstart_md, f"quickstart.md missing token: {token}")
    faq_md = twin_texts.get("faq.md", "")
    for entry in faq_entries:
        require(f"### {entry['question']}" in faq_md, f"faq.md missing question: {entry['question']}")
        require(entry["answer"] in faq_md, f"faq.md missing answer for: {entry['question']}")

    # schema.json
    try:
        schema = load_schema()
    except Exception as exc:  # noqa: BLE001
        errors.append(f"schema.json is invalid JSON: {exc}")
        schema = {}
    require(schema.get("@context") == "https://schema.org", "schema.json @context mismatch")
    graph = schema.get("@graph", [])
    require(isinstance(graph, list) and len(graph) >= 3, "schema.json @graph must have Product, SoftwareApplication, FAQPage")
    by_type = {node.get("@type"): node for node in graph if isinstance(node, dict)}
    product_node = by_type.get("Product", {})
    app_node = by_type.get("SoftwareApplication", {})
    faq_node = by_type.get("FAQPage", {})
    require(product_node.get("name") == "LeadSnap Pro Lifetime License", "schema Product name mismatch")
    require(product_node.get("url") == GUMROAD_URL, "schema Product url mismatch")
    require(product_node.get("image") == COVER_URL, "schema Product image mismatch")
    gumroad_offer = None
    for offer in product_node.get("offers", []):
        if offer.get("url") == GUMROAD_URL:
            gumroad_offer = offer
    require(bool(gumroad_offer), "schema Product missing Gumroad offer")
    if gumroad_offer:
        require(gumroad_offer.get("price") == "29.00", "schema Gumroad offer price mismatch")
        require(gumroad_offer.get("priceCurrency") == "USD", "schema Gumroad offer currency mismatch")
        require(gumroad_offer.get("availability") == "https://schema.org/InStock", "schema Gumroad offer availability mismatch")
    require(app_node.get("applicationCategory") == "BusinessApplication", "schema SoftwareApplication category mismatch")
    require("Firefox" in app_node.get("operatingSystem", "") and "Chrome" in app_node.get("operatingSystem", ""), "schema operatingSystem mismatch")
    schema_faq = [
        (item.get("name"), (item.get("acceptedAnswer") or {}).get("text"))
        for item in faq_node.get("mainEntity", [])
    ]
    expected_faq = [(entry["question"], entry["answer"]) for entry in faq_entries]
    require(schema_faq == expected_faq, "schema.json FAQPage entries must match catalog.json FAQ exactly")

    # llms.txt
    llms_path = ROOT / "llms.txt"
    llms = llms_path.read_text(encoding="utf-8") if llms_path.is_file() else ""
    require(llms.startswith("# LeadSnap Pro Lifetime License\n"), "llms.txt must start with the product H1")
    require("\n> " in llms, "llms.txt must have a blockquote summary")
    require("## Core docs" in llms, "llms.txt missing Core docs")
    require("## Machine-readable files" in llms, "llms.txt missing Machine-readable files")
    require("## Key facts" in llms, "llms.txt missing Key facts")
    require("## Optional" in llms, "llms.txt missing Optional")
    for token in ("$29", "$9", "$4.99", "$49", GUMROAD_URL, "Restore Pro", "Merchant of Record"):
        require(token in llms, f"llms.txt missing token: {token}")
    for name in TWINS:
        require(f"{RAW_BASE}/{name}" in llms, f"llms.txt does not index {name}")
    for target in ("llms-full.txt", "catalog.json", "schema.json", "README.md"):
        require(f"{RAW_BASE}/{target}" in llms, f"llms.txt does not link {target}")

    # llms-full.txt
    full_path = ROOT / "llms-full.txt"
    if not full_path.is_file():
        errors.append("missing llms-full.txt")
    else:
        require(full_path.read_text(encoding="utf-8") == render_full(), "llms-full.txt is stale; run scripts/verify.py --write")

    # README.md
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8") if readme_path.is_file() else ""
    for target in ("llms.txt", "llms-full.txt", "catalog.json", "schema.json"):
        require(f"{RAW_BASE}/{target}" in readme, f"README.md missing link to {target}")
    for name in TWINS:
        require(f"{RAW_BASE}/{name}" in readme, f"README.md missing link to {name}")
    for token in (GUMROAD_URL, CWS_URL, AMO_URL, LANDING_URL, "python3 -m unittest discover -s tests -v", "python3 scripts/verify.py --check", "python3 scripts/verify.py --write", "not needed", "Google", "MIT", "All Rights Reserved"):
        require(token in readme, f"README.md missing token: {token}")

    # All text files: forbidden strings, dashes, external URLs, raw links
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        for char, label in (("\u2014", "em dash"), ("\u2013", "en dash")):
            require(char not in text, f"{rel} contains an {label}")
        if path.suffix == ".py":
            continue
        lower = text.lower()
        for bad in FORBIDDEN_TEXT:
            require(bad.lower() not in lower, f"{rel} contains forbidden text: {bad}")
        for url in URL_RE.findall(text):
            clean = url.rstrip(".,;:")
            if not _is_allowed_external(clean):
                errors.append(f"{rel} has unapproved external URL: {clean}")
            if clean.startswith(RAW_BASE + "/"):
                target = clean[len(RAW_BASE) + 1:].split("#", 1)[0].split("?", 1)[0]
                if not (ROOT / target).is_file():
                    errors.append(f"{rel} links a missing raw file: {target}")

    return errors


def validate() -> None:
    errors = collect_errors()
    if errors:
        print(f"FAILED with {len(errors)} error(s):", file=sys.stderr)
        for error in errors:
            print(f" - {error}", file=sys.stderr)
        raise SystemExit(1)
    catalog = load_catalog()
    print(
        "OK: "
        f"{len(TWINS)} Markdown twins, {len(catalog.get('faq', []))} FAQ entries, "
        f"{len(catalog.get('comparison', []))} comparison rows, "
        f"llms.txt {len((ROOT / 'llms.txt').read_text(encoding='utf-8'))} chars, "
        f"llms-full.txt {len((ROOT / 'llms-full.txt').read_text(encoding='utf-8'))} chars."
    )


def write_full() -> None:
    content = render_full()
    (ROOT / "llms-full.txt").write_text(content, encoding="utf-8")
    print(f"Wrote llms-full.txt ({len(content)} chars)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the LeadSnap Pro Lifetime License llms.txt bundle")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="validate committed files (default)")
    mode.add_argument("--write", action="store_true", help="rebuild llms-full.txt from the Markdown twins")
    args = parser.parse_args()
    if args.write:
        write_full()
        validate()
        return 0
    validate()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
