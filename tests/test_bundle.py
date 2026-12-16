import hashlib
import json
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import verify  # noqa: E402


class LeadSnapBundleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = verify.load_catalog()
        cls.schema = verify.load_schema()
        cls.llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        cls.full = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.twins = {
            name: (ROOT / name).read_text(encoding="utf-8") for name in verify.TWINS
        }

    def test_validation_has_no_errors(self):
        self.assertEqual(verify.collect_errors(), [])

    def test_catalog_pricing_and_plans(self):
        p = self.catalog["pricing"]
        self.assertEqual(p["currency"], "USD")
        self.assertEqual(p["interval"], "one-time")
        self.assertEqual(p["billing_platform"], "Gumroad")
        self.assertFalse(p["subscription"])
        self.assertEqual(p["gumroad_lifetime"]["price_usd"], 29.0)
        self.assertEqual(p["gumroad_lifetime"]["status"], "on_sale")
        self.assertEqual(p["gumroad_lifetime"]["availability"], "InStock")
        self.assertEqual(p["gumroad_lifetime"]["merchant_of_record"], "Gumroad")
        self.assertEqual(p["direct_stripe_lifetime"]["price_usd"], 9.0)
        self.assertEqual(p["direct_stripe_monthly"]["price_usd"], 4.99)
        self.assertEqual(p["all_extensions_bundle"]["price_usd"], 49.0)
        self.assertEqual(p["free_tier"]["lead_limit"], 25)
        self.assertEqual(p["free_tier"]["trial_days"], 7)
        self.assertFalse(p["free_tier"]["trial_card_required"])
        self.assertFalse(p["gumroad_recurring_billing_observed"])
        self.assertFalse(p["gumroad_refund_policy_stated_on_listing"])
        self.assertAlmostEqual(4.99 * 12, 59.88, places=2)
        self.assertAlmostEqual(24 * 12, 288, places=2)
        self.assertAlmostEqual(48 * 12, 576, places=2)
        self.assertAlmostEqual(29 * 12, 348, places=2)
        self.assertAlmostEqual(39 * 12, 468, places=2)
        self.assertAlmostEqual(49 * 12, 588, places=2)
        self.assertAlmostEqual(8.95 * 12, 107.40, places=2)
        self.assertAlmostEqual(9.95 * 12, 119.40, places=2)

    def test_twins_are_unique_self_contained_and_attributed(self):
        hashes = set()
        for name, text in self.twins.items():
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            self.assertNotIn(digest, hashes, f"duplicate twin content: {name}")
            hashes.add(digest)
            self.assertTrue(text.startswith("# LeadSnap Pro"), name)
            self.assertEqual(len(re.findall(r"^# ", text, re.M)), 1, name)
            self.assertIn(verify.GUMROAD_URL, text, name)
            self.assertIn(f"Last verified: {verify.SNAPSHOT_DATE}", text, name)
            self.assertIn(verify.TWIN_FOOTER, text, name)
            self.assertGreaterEqual(len(text), 700, name)
            self.assertTrue(any(line.startswith("> ") for line in text.splitlines()[:8]), name)

    def test_llms_txt_indexes_complete_set(self):
        self.assertTrue(self.llms.startswith("# LeadSnap Pro Lifetime License\n"))
        self.assertIn("## Core docs", self.llms)
        self.assertIn("## Machine-readable files", self.llms)
        self.assertIn("## Key facts", self.llms)
        self.assertIn("## Optional", self.llms)
        self.assertIn(verify.GUMROAD_URL, self.llms)
        for token in ("$29", "$9", "$4.99", "$49", "Merchant of Record", "Restore Pro"):
            self.assertIn(token, self.llms)
        for name in verify.TWINS:
            self.assertIn(f"{verify.RAW_BASE}/{name}", self.llms)
        for target in ("llms-full.txt", "catalog.json", "schema.json", "README.md"):
            self.assertIn(f"{verify.RAW_BASE}/{target}", self.llms)

    def test_llms_full_matches_renderer(self):
        self.assertEqual(self.full, verify.render_full())
        self.assertTrue(self.full.startswith("# LeadSnap Pro Lifetime License: Complete Machine-Readable Reference"))
        for name, text in self.twins.items():
            self.assertIn(text.strip(), self.full, name)

    def test_faq_answers_match_catalog_and_schema(self):
        faq_md = self.twins["faq.md"]
        catalog_faq = self.catalog["faq"]
        self.assertGreaterEqual(len(catalog_faq), 12)
        for entry in catalog_faq:
            self.assertIn(f"### {entry['question']}", faq_md)
            self.assertIn(entry["answer"], faq_md)
            self.assertGreater(len(entry["answer"]), 80)
        graph = {node.get("@type"): node for node in self.schema["@graph"]}
        schema_faq = [
            (item.get("name"), (item.get("acceptedAnswer") or {}).get("text"))
            for item in graph["FAQPage"]["mainEntity"]
        ]
        self.assertEqual(schema_faq, [(e["question"], e["answer"]) for e in catalog_faq])

    def test_schema_jsonld_offers_and_faq(self):
        self.assertEqual(self.schema["@context"], "https://schema.org")
        graph = {node.get("@type"): node for node in self.schema["@graph"]}
        product = graph["Product"]
        self.assertEqual(product["name"], "LeadSnap Pro Lifetime License")
        self.assertEqual(product["url"], verify.GUMROAD_URL)
        offers = product["offers"]
        self.assertEqual(len(offers), 4)
        by_url = {offer["url"]: offer for offer in offers}
        self.assertEqual(by_url[verify.GUMROAD_URL]["price"], "29.00")
        self.assertEqual(by_url[verify.GUMROAD_URL]["priceCurrency"], "USD")
        self.assertEqual(by_url[verify.GUMROAD_URL]["availability"], "https://schema.org/InStock")
        self.assertEqual(by_url[verify.STRIPE_ONCE_URL]["price"], "9.00")
        self.assertEqual(by_url[verify.STRIPE_MONTH_URL]["price"], "4.99")
        self.assertEqual(by_url[verify.STRIPE_BUNDLE_URL]["price"], "49.00")
        app = graph["SoftwareApplication"]
        self.assertEqual(app["applicationCategory"], "BusinessApplication")
        self.assertIn("Chrome", app["operatingSystem"])
        self.assertIn("Firefox", app["operatingSystem"])
        self.assertEqual(app["offers"]["url"], verify.GUMROAD_URL)
        for question in graph["FAQPage"]["mainEntity"]:
            self.assertEqual(question["@type"], "Question")
            self.assertEqual(question["acceptedAnswer"]["@type"], "Answer")

    def test_features_and_activation_facts(self):
        features = self.twins["features.md"]
        for token in (
            "Unlimited",
            "Duplicate finder",
            "{{first_name}}",
            "{{company}}",
            "{{source}}",
            "Zapier",
            "Make",
            "n8n",
            "1.0.12",
            "1.0.11",
            "UTF-8 CSV",
            "Five-stage pipeline",
            "25",
            "7-day",
        ):
            self.assertIn(token, features, token)
        activation = self.twins["activation-and-license.md"]
        for token in ("Restore Pro", "Settings", "checkout email", "Activation & Quick-Start Guide PDF", "leadsnap"):
            self.assertIn(token, activation, token)
        self.assertEqual(self.catalog["activation"]["product_slug"], "leadsnap")
        self.assertIn("Restore Pro", self.catalog["activation"]["restore_command"])

    def test_privacy_and_permissions(self):
        privacy = self.twins["privacy-and-permissions.md"]
        for token in (
            "chrome.storage.local",
            "local WebExtension storage",
            "contextMenus",
            "activeTab",
            "notifications",
            "alarms",
            "optional host permissions",
            "one-way hashes",
            "benthepythondev0@gmail.com",
        ):
            self.assertIn(token, privacy, token)
        self.assertFalse(self.catalog["privacy"]["cloud_account_required"])
        self.assertFalse(self.catalog["privacy"]["cloud_upload"])
        self.assertEqual(
            self.catalog["privacy"]["permissions"],
            ["storage", "contextMenus", "activeTab", "notifications", "alarms"],
        )
        pdf = self.catalog["files"]["gumroad_included_pdf"]
        self.assertEqual(pdf["formats"], ["PDF"])
        self.assertEqual(pdf["count"], 1)

    def test_comparison_cost_math(self):
        comparison = self.twins["comparison.md"]
        for token in ("folkX", "OnePageCRM", "Skrapp", "Snov.io", "Wiza", "$288", "$576", "$348", "$468", "$588", "EUR 107.40"):
            self.assertIn(token, comparison, token)
        self.assertEqual(len(self.catalog["comparison"]), 7)
        tools = {row["tool"]: row for row in self.catalog["comparison"]}
        self.assertIn("$29 one-time", tools["LeadSnap Pro (Gumroad lifetime)"]["price_cited"])
        self.assertIn("$9 once or $4.99/month", tools["LeadSnap Pro (direct Stripe)"]["price_cited"])

    def test_attribution_and_no_dead_hosts(self):
        for name, text in list(self.twins.items()) + [("README.md", self.readme), ("llms.txt", self.llms)]:
            self.assertIn("benthepythondev.gumroad.com/l/qvbpox", text, name)
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.suffix not in {".md", ".txt", ".json", ".py"}:
                continue
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, path.name)
            self.assertNotIn("\u2013", text, path.name)
            if path.suffix == ".py":
                continue
            for bad in ("leadsnap.io", "146-59-68-85", "TODO", "TBD", "lorem ipsum"):
                self.assertNotIn(bad.lower(), text.lower(), f"{path.name} has {bad}")

    def test_readme_and_scripts_present(self):
        self.assertTrue((ROOT / "scripts" / "verify.py").is_file())
        self.assertTrue((ROOT / "LICENSE").is_file())
        self.assertTrue((ROOT / ".gitignore").is_file())
        self.assertIn("python3 -m unittest discover -s tests -v", self.readme)
        self.assertIn("python3 scripts/verify.py --check", self.readme)
        self.assertIn("python3 scripts/verify.py --write", self.readme)
        self.assertIn("not needed", self.readme)
        self.assertIn("Google", self.readme)
        compile((ROOT / "scripts" / "verify.py").read_text(encoding="utf-8"), "verify.py", "exec")
        self.assertTrue(json.loads((ROOT / "schema.json").read_text(encoding="utf-8"))["@graph"])


if __name__ == "__main__":
    unittest.main()
