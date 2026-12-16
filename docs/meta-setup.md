# Meta / WhatsApp setup

Last updated: 2026-12-17

## IDs (not secret)

| What | Value |
|---|---|
| App name | Vela |
| Business portfolio | Vela (unverified) |
| Phone number ID (test number) | `1679142991941517` |
| WhatsApp Business Account ID | `2663567514148605` |

## Secrets (never commit, never paste in chat)

- **Access token**: kept in password manager, later in `.env` / Render env vars.
  - The token from API Setup expires in **24h**. Replace it with a permanent System User token in S4.

## Decisions

- **No business verification.** Not worth registering a business for a portfolio project.
- **Test number for Phases 0–3:** max **5 recipients** (owner + 4 friends), free.
- **Own number in Phase 4:** unverified cap is ~**250 new people / rolling 24h** for messages we start (9 AM alert). Replies inside a user-opened 24h window are not capped. *(Confirm in Meta docs before Phase 4.)*
- **Do NOT** click "Become a Tech Provider". It's irreversible and not for us.

## Open issue: account locked (2026-12-17)

- Every send fails with **131031 "Business Account locked"**, even with a fresh token.
- Done so far: filled in business details (website placeholder `velajobs.co`), turned on 2FA.
- Next: wait 24h, send `hello_world` once. If still locked, check WhatsApp Manager for a banner/appeal.

## Before Phase 4

- [ ] Get a spare SIM that is **not** on WhatsApp (a number can't be on the app and the API at once).
- [ ] Add a payment method to the WhatsApp Business Account (template messages are paid).
- [ ] Re-check the unverified messaging limit in Meta docs.
