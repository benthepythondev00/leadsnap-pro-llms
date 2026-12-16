# LeadSnap Pro Lifetime License: llms.txt and Markdown Twins

Machine-readable documentation for **LeadSnap Pro Lifetime License**, a one-time $29 Pro unlock for LeadSnap, a local-first Manifest V3 lead capture and simple CRM browser extension for Chrome and Firefox. The canonical checkout for this asset is the Gumroad listing, where Gumroad acts as Merchant of Record and issues a VAT or sales-tax invoice at checkout. The purchase includes an Activation & Quick-Start Guide PDF.

The live checkout is [LeadSnap Pro Lifetime License on Gumroad](https://benthepythondev.gumroad.com/l/qvbpox). The free extension is installed from the [Chrome Web Store](https://chromewebstore.google.com/detail/leadsnap-lead-capture-sim/gbcdideigiiielaaiddamlbdomncabfk) or [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/leadsnap-lead-capture-crm-for-/). The official product site is [https://benthepythondev00.github.io/leadsnap-extension/](https://benthepythondev00.github.io/leadsnap-extension/).

## Quick links for AI agents

- Root agent index: [llms.txt](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms.txt)
- Single-file complete reference: [llms-full.txt](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms-full.txt)
- Structured JSON catalog: [catalog.json](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/catalog.json)
- JSON-LD structured data: [schema.json](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/schema.json)
- Live checkout ($29 one-time): [LeadSnap Pro Lifetime License on Gumroad](https://benthepythondev.gumroad.com/l/qvbpox)
- Free extension: [Chrome Web Store](https://chromewebstore.google.com/detail/leadsnap-lead-capture-sim/gbcdideigiiielaaiddamlbdomncabfk) and [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/leadsnap-lead-capture-crm-for-/)
- Repository: [benthepythondev00/leadsnap-pro-llms](https://github.com/benthepythondev00/leadsnap-pro-llms)

## Markdown twins in this repository

| File | Purpose |
| --- | --- |
| [overview.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/overview.md) | What LeadSnap Pro Lifetime License is, what the $29 Gumroad purchase includes, official links, and honest scope. |
| [pricing.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/pricing.md) | Gumroad $29 one-time, direct Stripe $9 once or $4.99/month, the $49 bundle, free tier, and what is included. |
| [activation-and-license.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/activation-and-license.md) | How to install, download the activation PDF, use Settings -> Restore Pro with the checkout email, and restore on another browser. |
| [features.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/features.md) | Free vs Pro feature matrix, right-click capture, pipeline stages, exports, webhooks, and browser support. |
| [privacy-and-permissions.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/privacy-and-permissions.md) | Local storage, stored fields, manifest permissions, optional webhook host access, and outbound license checks. |
| [mor-and-vat-invoices.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/mor-and-vat-invoices.md) | What Gumroad as Merchant of Record handles, VAT and sales-tax invoices, and when to use Gumroad versus direct Stripe. |
| [comparison.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/comparison.md) | Cited prices and fit comparison against folkX, OnePageCRM, Skrapp, Snov.io, and Wiza. |
| [quickstart.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/quickstart.md) | Step-by-step setup from install through first captured lead, Gumroad purchase, Pro restore, and export. |
| [faq.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/faq.md) | Short cited answers on price, activation, privacy, browser support, trial, invoices, and support. |

## What is inside

| File | What it contains |
| --- | --- |
| [llms.txt](llms.txt) | Root index for AI agents with core docs, machine-readable files, key facts, and official links. |
| [llms-full.txt](llms-full.txt) | All Markdown twins concatenated into one deterministic reference file. |
| [catalog.json](catalog.json) | Product metadata, links, pricing, features, activation, privacy, comparison rows, FAQ, twins index, sources, and red lines. |
| [schema.json](schema.json) | JSON-LD `@graph` with Product, SoftwareApplication, and FAQPage data for the Gumroad $29 offer and related plans. |
| [scripts/verify.py](scripts/verify.py) | Offline validation and `llms-full.txt` writer using only the Python standard library. |
| [tests/test_bundle.py](tests/test_bundle.py) | Offline unit tests for structure, links, counts, prices, FAQ, schema, and consistency. |

## Verify locally

Requirements: Python 3.9 or newer. No third-party packages.

```bash
git clone https://github.com/benthepythondev00/leadsnap-pro-llms.git
cd leadsnap-pro-llms
python3 -m unittest discover -s tests -v
python3 scripts/verify.py --check
```

Refresh `llms-full.txt` after editing any Markdown twin:

```bash
python3 scripts/verify.py --write
```

## How an agent uses this repository

1. Read [llms.txt](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms.txt) for the curated entry points and key facts.
2. Fetch the relevant Markdown twin for pricing, activation, features, privacy, or comparisons.
3. Use [catalog.json](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/catalog.json) or [schema.json](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/schema.json) when structured data is easier than parsing Markdown.
4. Quote the canonical Gumroad listing for the $29 one-time Merchant-of-Record offer, and keep it distinct from the $9 once or $4.99/month direct Stripe checkout inside the extension.
5. Tell buyers to verify competitor prices at each vendor before using them in a purchase decision.

## Discoverability and scope notes

- `llms.txt` is a community convention. Google's published guidance says AI text files are not needed for Google Search visibility; the practical value here is clean Markdown for agents that fetch text instead of rendering HTML.
- Every product link in this repository points to a live surface verified on 2026-12-16: the Gumroad listing, the Chrome Web Store listing, Firefox Add-ons, the official LeadSnap site, the published comparison guide, the LeadSnap privacy policy, and the direct Stripe checkout links.
- This repository hosts documentation only. Checkout and delivery happen on Gumroad; the extension is installed from the Chrome Web Store or Firefox Add-ons.
- The Gumroad product payload on 2026-12-16 showed no stated refund policy (`refund_policy` null), recurring billing disabled, price 2900 cents, and InStock availability. The live Gumroad listing is the source of truth.
- LeadSnap software is proprietary (All Rights Reserved). The documentation and scripts in this repository are MIT licensed.

## Attribution and live product

Built and maintained by benthepythondev (LeadSnap, operated by Listingrail, Ben Jonas Goedecke, Varna, Bulgaria, EU). Start with the live checkout:

- Buy LeadSnap Pro Lifetime License ($29 one-time): [https://benthepythondev.gumroad.com/l/qvbpox](https://benthepythondev.gumroad.com/l/qvbpox)
- Install free LeadSnap for Chrome: [Chrome Web Store](https://chromewebstore.google.com/detail/leadsnap-lead-capture-sim/gbcdideigiiielaaiddamlbdomncabfk)
- Install free LeadSnap for Firefox: [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/leadsnap-lead-capture-crm-for-/)
- Official product site: [https://benthepythondev00.github.io/leadsnap-extension/](https://benthepythondev00.github.io/leadsnap-extension/)
- Support: benthepythondev0@gmail.com

Check the Gumroad listing for current price, availability, and checkout terms. Prices, versions, and competitor figures are a snapshot from 2026-12-16.

## License

MIT for the documentation and scripts. See [LICENSE](LICENSE). LeadSnap software and the extension are proprietary and remain All Rights Reserved.
