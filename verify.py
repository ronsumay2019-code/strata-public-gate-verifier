# verify.py — Strata Public Gate offline verifier
# Usage: python verify.py <receipt.json> <public_key_b64url>
# Requires: pip install cryptography jcs
# Zero network. Zero trust in server. Verifies Ed25519 + RFC 8785 JCS.
import sys, json, hashlib, base64
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature
import jcs

def b64url(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))

if len(sys.argv) != 3:
    print("Usage: python verify.py <receipt.json> <public_key_b64url>")
    sys.exit(1)

with open(sys.argv[1], encoding="utf-8-sig") as f:
    receipt = json.load(f)
pub = Ed25519PublicKey.from_public_bytes(b64url(sys.argv[2]))
att = receipt.pop("attestation")
if att.get("alg") != "Ed25519":
    print("INVALID — attestation.alg must be Ed25519.")
    sys.exit(2)
digest = hashlib.sha256(jcs.canonicalize(receipt)).digest()  # jcs returns UTF-8 bytes
try:
    pub.verify(b64url(att["signature_b64url"]), digest)
except (InvalidSignature, ValueError):
    print("INVALID — signature failed or receipt tampered. Do not trust this receipt.")
    sys.exit(2)
print(f"VALID — {receipt['ids']['run_id']}")
print(f"Verdict: {receipt.get('policy', {}).get('u11_auditor_verdict', '(no policy in this test receipt)')}")
_p = receipt.get('policy', {})
print(f"Gate: {_p.get('gate_status', '(no policy)')} | Shelf: {_p.get('shelf', '(no policy)')}")
print(f"Trust scope: {receipt['trust_scope']}")
print(f"Flight seq: {receipt['integrity']['flight_seq']} | Payload: {receipt['integrity']['payload_sha256'][:16]}...")
