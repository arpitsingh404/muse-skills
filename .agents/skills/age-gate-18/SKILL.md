---
name: age-gate-18
description: Age verification and 18+ consent gate — verify phone/SIM via OTP, show a Continue 18+ button, block underage users, log consent, and enforce adult-content safety rules. Use when the user asks for 18+ age verification, mobile/SIM OTP verification, a Continue 18+ gate, age-restricted access, or adult-content consent checks.
metadata:
  short-description: 18+ SIM/OTP age verification and Continue 18+ consent gate
argument-hint: "[verify|continue|status]"
---

# Age Gate 18+

Age verification and 18+ consent gate for adult-restricted features. Verify the
user's mobile number (SIM/OTP), require an explicit **Continue 18+** action, and
refuse anyone who is underage or does not consent.

## When to use
- Before enabling any 18+ / age-restricted feature, content, or purchase.
- When building onboarding, KYC-lite, or consent screens for an AI agent or app.
- Whenever a user asks to change/disable age verification.

## Hard rules
- **18+ only.** If age/DOB is unknown or shows under 18, block and do not enable the feature.
- **No minors.** Never generate, describe, or facilitate sexual content involving minors.
- **Explicit consent.** A verified phone number alone is not consent — the user must also tap **Continue 18+** (or send the command).
- **No NCII.** Refuse non-consensual intimate content and do not help distribute it.
- **Data minimization.** Store only: `age_verified=true/false`, `method="mobile_otp"`, `verified_at`, and a salted hash of the phone number. Do not store raw OTPs or full phone logs.
- **Fail closed.** If verification service/OTP fails, keep the feature locked.
- Verification is per account, not per message; re-check if the account changes.

## Verification flow
1. **Prompt** — show the age notice and ask the user to verify their mobile number.
2. **Mobile/SIM check** — collect phone number in E.164 format (`+91XXXXXXXXXX`), send OTP via SMS/SIM provider, ask user to enter the 6-digit code.
3. **OTP rules** — 5 min expiry, max 5 attempts, resend cooldown 30–60s, rate-limit per number + IP.
4. **Age confirmation** — ask for DOB (YYYY-MM-DD) or an "I confirm I am 18+" checkbox. Reject if DOB indicates under 18.
5. **Consent button** — only after OTP + age confirm, show the **Continue 18+** / **Exit** actions.
6. **Unlock** — mark account `age_verified=true` only on **Continue 18+**; persist timestamp + consent version.
7. **Exit** — clear pending flow, keep feature locked, offer safe mode.

## UI contract
- Button label: `Continue 18+` (exact), plus `Exit` / `Cancel`.
- Callback/command id: `age_gate:continue_18` and `age_gate:exit`.
- CLI/slash command: `/continue_18plus` (only valid after OTP verification).
- Show short notice: "Only for adults 18+. By continuing you confirm you are 18 or older and consent to age-restricted content."
- Never auto-continue; require an explicit tap/message from the user.

### Telegram inline button example
```json
{
  "inline_keyboard": [[
    { "text": "Continue 18+", "callback_data": "age_gate:continue_18" },
    { "text": "Exit", "callback_data": "age_gate:exit" }
  ]]
}
```
Handle callback only when `verified_phone == true`; otherwise re-show the OTP step.

### Web/HTML button example
```html
<button id="continue18" disabled>Continue 18+</button>
<script>
  // enable only after OTP verification succeeds
  function onOtpVerified() { document.getElementById('continue18').disabled = false; }
  document.getElementById('continue18').onclick = () => {
    // record age_verified=true + consent version, then unlock
  };
</script>
```

## Safe messaging
- Refuse explicit sexual content generation even after verification; this gate
  only controls access to age-restricted features, not content policy.
- If the user says they are under 18, stop the flow and do not ask for more data.
- Provide support/contact text for appeals or mistaken DOB.

## Anti-patterns
- Enabling 18+ features after OTP without the explicit Continue 18+ consent tap.
- Storing raw OTPs, full phone numbers, or ID documents in logs.
- Letting "Yes I'm 18" text alone bypass mobile verification when verification is available.
- Retrying OTP endlessly instead of rate-limiting and failing closed.
