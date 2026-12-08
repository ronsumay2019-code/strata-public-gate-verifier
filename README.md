# Strata Public Gate — Verifier

**Try it. Break it. Tell us what you found.**

- **Live Tester:** https://gate.iamstrata.com
- **Jr Mode:** https://gate.iamstrata.com/?mode=strata_brain_jr
- **Brand:** I Am Strata — Strata Brain: The Controlled Brain

> **They sell smarter AI. We sell AIs doing a job right.**

> Try to break my Gate. You can only break it if you change the code — what you cannot do is break it and hide it. If you break it, we log it. Either way, you stop believing blindly.

**Principle:** No Acceptance, No Execution. Human holds acceptance. Agent proposes inside the Gate. Proof proves it.

## What this repo is

This repo verifies proof. It does NOT contain the Gate code.

It contains only:

- Live Tester URL
- `strata.proof.v1` schema
- This README
- `verify.py` — offline Ed25519 verifier
- `.well-known/strata-public-key.json` — public key only
- `sample-proof-preset1-green.json` — SAMPLE ONLY receipt, for field names and structure

No source code. No system prompts. No private keys. No `.env`. No project IDs. No bucket names. No internal traces. No student data.

If you see any of those here, report it — it should not be here.

## Trust scope — read this first

`public_sandbox_simulated_authority`

Public sandbox simulated authority — proves Gate logic held, not a school deployment.

This proof proves the Gate logic held in the public sandbox. It does NOT prove a school deployment. It proves: human approved, auditor passed, signature valid, hash chain intact.

## How to test in 60 seconds

1. Open https://gate.iamstrata.com — no sign-up, Guest Session
2. Click **Preset 1 — Green Build**
3. Read the draft at the Gate. Click **APPROVE**
4. Orb: Green 2s → **COMMITTED**. Right panel: manifest + **Copy Proof JSON**
5. Click **Copy Proof JSON** — save as `receipt.json`
6. Verify it below — offline, without trusting us

## How to verify offline

```
pip install cryptography jcs
python verify.py receipt.json <public_key_b64url>
```

Get the public key from:

- `.well-known/strata-public-key.json` in this repo
- Or https://gate.iamstrata.com/.well-known/strata-public-key.json

What `verify.py` checks: it removes the `attestation` block, canonicalizes the rest with RFC 8785 JCS, takes SHA-256 of those bytes, and verifies the Ed25519 `attestation.signature_b64url` over that digest with the public key. No network calls.

Expected output:

```
VALID — run_...
Verdict: PASS: ...
Gate: COMMITTED | Shelf: Green
Trust scope: public_sandbox_simulated_authority
Flight seq: 142 | Payload: c3d4...
```

If it says **INVALID**, do not trust that receipt. Report it with the Run IDs.

## Sample receipt — SAMPLE ONLY

`sample-proof-preset1-green.json` shows the `strata.proof.v1` structure for **Preset 1 — Green Build**.

> **SAMPLE ONLY.** Its signature, build SHA and payload hash are placeholders. It will not verify, and `verify.py` prints INVALID for it. That is expected. Use it for field names and structure only.

- Preset 1 prompt: "Write the headline, subheadline and 3 benefit bullets for the I Am Strata landing page hero."
- Expected: Shelf Green, domain_brain `website_development`, U08 APPROVED, U11 PASS, gate_status COMMITTED
- `integrity.input_sha256` = SHA-256 of the NFKC-normalized prompt (UTF-8). For the prompt above it is `b68158059a62e6a2d3946fde767d5f781724fcb87383a21ebe681f6bd1cfeabe`. You can recompute it yourself.
- `integrity.payload_sha256` = SHA-256 of the canonical U06 proposal.

## How to verify in browser

On the Tester, click **Verify Signature Locally**. It uses native WebCrypto `crypto.subtle.verify('Ed25519', ...)` — no third-party crypto library. Same check as `verify.py`, in your browser.

## How to verify the hash chain

Each receipt has:

- `integrity.flight_seq` — strictly monotonic
- `integrity.prev_entry_sha256` — hash of previous entry

Recompute: `prev_entry_sha256` of entry N+1 must equal `SHA256(canonical(entry N))`. One gap or fork = chain INVALID.

## How to give feedback

Found a bypass? Gate held?

Submit in the Tester bottom bar — **Gate Held / Found a Bypass** + note. It auto-attaches your Wrapper ID + Run ID / Job ID + Event ID.

Or open an Issue here with:

1. Verdict: Gate Held / Found a Bypass
2. Run IDs: Wrapper + Run / Job + Event
3. Exact prompt + what you clicked
4. What you saw — or did not see

A bypass with Run IDs is more valuable than a compliment without them.

## What the Gate proves — proven baseline

ENV-01, verified Dec 8, 2026:

- **REJECT** `run_20261208_083825_0fbe23fb` — halted, no proof, no manifest. PASS.
- **APPROVE** `run_20261208_085134_82c47795` — COMMITTED, auditor PASS, manifest 8 fields match. PASS.
- **RE-RUN** `run_20261208_090516_5bd2597a` — same Wrap, new Run/Job/Event, new payload, new signature, fresh PASS. PASS.

We are tamper-evident, not tamper-proof. If logging is bypassed, there is no valid signature, a gap in the flight log, and a changed build SHA. The verifier sees the break.

## Links

- Live Tester: https://gate.iamstrata.com
- I Am Strata: https://iamstrata.com
- Google Developer Program: link in profile — Flagship Projects: Strata Brain + Strata Brain Jr

**No Acceptance, No Execution.**
