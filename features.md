# LeadSnap Pro Features: Free vs Lifetime Pro

> LeadSnap captures contact details from any webpage with a right-click and manages them in a local five-stage CRM. The free tier keeps up to 25 saved leads after a 7-day Pro trial; Pro removes the lead limit and adds duplicate merge, email templates, follow-up reminders, JSON webhook push, and deal value and address fields.

Canonical buyer page: https://benthepythondev.gumroad.com/l/qvbpox
Agent index: https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms.txt
Last verified: 2026-12-16

## Capture from any webpage

1. Highlight contact details on a webpage: a name, email address, phone number, company name, LinkedIn URL, or website.
2. Right-click and choose "Add to LeadSnap".
3. Review the parsed fields and click "Save Lead". LeadSnap attaches the source page URL automatically.

LeadSnap parses only the selected text and never scrapes pages in the background. The same flow works on LinkedIn profiles, agency team pages, directories, speaker bios, and newsletters.

## Free vs Pro feature matrix

| Feature | Free | Pro (lifetime) |
| --- | --- | --- |
| Saved leads | Up to 25 forever after the 7-day trial | Unlimited in local browser storage |
| Right-click capture and contact parsing | Yes | Yes |
| Five-stage pipeline (New, Contacted, Proposal, Won, Lost) | Yes | Yes |
| Search, notes, and tags | Yes | Yes |
| UTF-8 CSV and JSON export | Yes | Yes |
| Duplicate finder with one-click merge | No | Yes, by email, profile URL, or name and company |
| Email outreach templates | No | Yes, with `{{first_name}}`, `{{company}}`, and `{{source}}` |
| Follow-up reminders and toolbar badge | No | Yes, with browser notifications |
| JSON webhook push to Zapier, Make, or n8n | No | Yes, one click per lead |
| Deal value and address fields | No | Yes |

## Pro feature details

- **Unlimited saved leads:** Pro removes the 25-lead free cap. Leads stay in the local browser extension storage instead of a cloud database.
- **Duplicate finder and merge:** Finds the same person saved twice by email, profile URL, or name and company, then merges the records in one click.
- **Email templates:** Pre-fills Gmail or the default mail app with tokens for the lead first name, company, and source.
- **Follow-up reminders:** Stores a follow-up date and time per lead, shows a due-count badge on the toolbar icon, and fires a browser notification at the scheduled time.
- **Webhook push:** Sends lead JSON to the user's own Zapier, Make, or n8n webhook URL. The extension asks for optional host access only for the webhook host entered in Settings.
- **Deal value and address fields:** Adds deal value and street address to each lead record for pipeline prioritization.
- **Export:** UTF-8 CSV with a byte order mark for Excel and JSON backup files remain available in both tiers.

## Browser support and versions observed on 2026-12-16

| Browser store | Listing | Version | Updated |
| --- | --- | --- | --- |
| Chrome Web Store | [LeadSnap - Lead Capture & Simple CRM for Freelancers](https://chromewebstore.google.com/detail/leadsnap-lead-capture-sim/gbcdideigiiielaaiddamlbdomncabfk) | 1.0.12 | 2026-12-13 |
| Firefox Add-ons | [LeadSnap - Lead Capture & CRM for Freelancers](https://addons.mozilla.org/en-US/firefox/addon/leadsnap-lead-capture-crm-for-/) | 1.0.11 | 2026-12-11 |

Both builds are Manifest V3. The observed Chrome Web Store manifest and the Firefox 1.0.11 XPI manifest declare `storage`, `contextMenus`, `activeTab`, `notifications`, and `alarms`, with optional host permissions for a user-entered webhook URL.

## Related documentation

- [Pricing and Checkout Options](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/pricing.md)
- [Privacy, Local Storage, and Permissions](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/privacy-and-permissions.md)
- [Install, Capture, Buy, and Export Quickstart](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/quickstart.md)

Last verified: 2026-12-16

Snapshot: 2026-12-16 (Gumroad listing qvbpox). Canonical buyer page: https://benthepythondev.gumroad.com/l/qvbpox. Agent index: https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms.txt
