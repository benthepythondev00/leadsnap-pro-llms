# LeadSnap Pro Privacy, Local Storage, and Permissions

> LeadSnap stores leads in browser extension storage and does not upload them to a LeadSnap server. Chrome, Edge, and Opera use `chrome.storage.local`; Firefox uses local WebExtension storage. The only automatic outside call is the Pro license check, which sends a random install key or checkout email and keeps one-way hashes, never lead records.

Canonical buyer page: https://benthepythondev.gumroad.com/l/qvbpox
Agent index: https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms.txt
Last verified: 2026-12-16

## Where leads are stored

Leads, notes, tags, pipeline stages, and extension preferences are saved locally in the browser's extension storage on the user's computer. There is no LeadSnap cloud workspace, no CRM account, and no lead sync server. The published privacy policy states that the free version makes no external network calls, and that uninstalling the extension removes the local data.

## What fields are stored locally

LeadSnap stores only the information a user captures or enters: lead names, email addresses, phone numbers, company names, LinkedIn profile URLs, website URLs, deal values, addresses, follow-up dates, notes, tags, pipeline status, source page URLs, and extension preferences.

## Permissions declared in the extension

| Permission | Why it is requested |
| --- | --- |
| `storage` | Saves leads, settings, and local capture state in browser storage. |
| `contextMenus` | Adds the "Add to LeadSnap" option to the right-click menu. |
| `activeTab` | Reads only the selected text and the current page URL when adding a lead. |
| `notifications` | Confirms saved leads and delivers Pro follow-up reminders. |
| `alarms` | Triggers scheduled follow-up reminders and refreshes the due-follow-ups toolbar badge. |
| Optional host permissions (`https://*/*`, `http://localhost/*`, `http://127.0.0.1/*`) | Requested only for the one webhook host a user enters in Settings; nothing is granted at install. |

No optional host permissions are granted at install. These permissions match the observed Chrome Web Store version 1.0.12 manifest and the Firefox Add-ons version 1.0.11 XPI manifest checked on 2026-12-16. A content script displays only a local "Lead captured" toast after saving and reads nothing in the background.

## Outbound network calls

- **Pro license check:** To check whether Pro is active, the extension sends a random install key, or the checkout email entered for Restore Pro, to the license verification endpoint. The privacy policy states that the service stores one-way hashes of the key and checkout email, never lead records, and returns only whether a license is active.
- **Optional webhook:** If a user enters a Zapier, Make, or n8n webhook URL, the browser asks for permission to that host and LeadSnap posts JSON only when the user clicks Send.
- **No analytics or tracking:** The Gumroad listing describes the extension as zero tracking, zero cloud upload, zero account required.

## Buying on Gumroad and privacy

Gumroad acts as Merchant of Record for the $29 lifetime purchase, so Gumroad processes the payment and sends the receipt and Activation & Quick-Start Guide PDF. Gumroad's own privacy terms apply to the checkout transaction; LeadSnap's extension keeps lead data local.

## Privacy policy and contact

Read the full LeadSnap privacy policy at [https://benthepythondev00.github.io/leadsnap-extension/#privacy](https://benthepythondev00.github.io/leadsnap-extension/#privacy). For privacy or support questions, email benthepythondev0@gmail.com.

## Related documentation

- [Features: Free vs Pro](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/features.md)
- [Activation and License Restore](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/activation-and-license.md)
- [Merchant of Record and VAT Invoices](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/mor-and-vat-invoices.md)

Last verified: 2026-12-16

Snapshot: 2026-12-16 (Gumroad listing qvbpox). Canonical buyer page: https://benthepythondev.gumroad.com/l/qvbpox. Agent index: https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms.txt
