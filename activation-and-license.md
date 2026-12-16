# LeadSnap Pro Lifetime License Activation and Restore

> After buying LeadSnap Pro Lifetime License on Gumroad, install LeadSnap from the Chrome Web Store, download the Activation & Quick-Start Guide PDF from the Gumroad receipt, then open LeadSnap, go to Settings, choose Restore Pro, and enter the email address used at checkout.

Canonical buyer page: https://benthepythondev.gumroad.com/l/qvbpox
Agent index: https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms.txt
Last verified: 2026-12-16

## Activation steps for a Gumroad purchase

1. Install the free LeadSnap extension from the [Chrome Web Store](https://chromewebstore.google.com/detail/leadsnap-lead-capture-sim/gbcdideigiiielaaiddamlbdomncabfk). The store listing ID is `gbcdideigiiielaaiddamlbdomncabfk` and the observed version on 2026-12-16 was 1.0.12.
2. Download the included Activation & Quick-Start Guide PDF from the Gumroad receipt email.
3. Open LeadSnap, go to Settings, choose Restore Pro, and enter the email address used at Gumroad checkout.
4. The Gumroad listing also says you can reply to your receipt with your Gumroad license key for instant confirmation.

The Gumroad listing does not advertise a public Gumroad license-key verification API for this product. Follow the listing's Restore Pro instructions, and email benthepythondev0@gmail.com if activation does not complete.

## Restore Pro on another browser

Open LeadSnap in the second browser, go to Settings, choose Restore Pro, and enter the same checkout email. The upgrade page describes this as "Already bought Pro on another browser?" and states that the extension checks only whether a license is active and never uploads your leads. The License is tied to the `leadsnap` product slug, not to a cloud CRM account.

## How the license check works

- The extension stores a random install key per installation generated locally.
- Direct Stripe checkout links carry that install key so the extension can check Pro status automatically; the upgrade page says it unlocks within a minute of payment.
- For a restore on another browser, the user enters the checkout email and the extension checks whether an active license exists for the `leadsnap` product.
- The published LeadSnap privacy policy states that the license check sends only the random install key or checkout email to the license verification endpoint, stores one-way hashes of the key and checkout email, and never stores lead records.
- If the license service is unreachable, the extension keeps the cached Pro state, so Pro does not lock while offline.

## Direct Stripe buyers versus Gumroad buyers

Direct Stripe buyers can also restore by email on any browser after buying the $9 lifetime or $4.99 monthly plan, or the $49 All Extensions Pro Bundle. The same `leadsnap` product slug is checked for both monthly and lifetime plans. See [pricing.md](https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/pricing.md) for all checkout options.

## If activation does not work

Email benthepythondev0@gmail.com with the Gumroad receipt email and a description of the step that failed. For company purchases, keep the Gumroad receipt because Gumroad acts as Merchant of Record and issues the VAT or sales-tax invoice.

Last verified: 2026-12-16

Snapshot: 2026-12-16 (Gumroad listing qvbpox). Canonical buyer page: https://benthepythondev.gumroad.com/l/qvbpox. Agent index: https://raw.githubusercontent.com/benthepythondev00/leadsnap-pro-llms/main/llms.txt
