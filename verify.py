import sys, json, base64, hashlib
try:
    import jcs
    def canon(o):
        return jcs.canonicalize(o)
except ImportError:
    def canon(o):
        return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

def b64u_decode(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))

if len(sys.argv) < 3:
    print("Usage: py verify.py <receipt.json> <public_key_b64url>")
    sys.exit(2)

with open(sys.argv[1], encoding="utf-8-sig") as f:
    receipt = json.load(f)

att = receipt.get("attestation", {})
sig = b64u_decode(att.get("signature_b64url", ""))
pub = Ed25519PublicKey.from_public_bytes(b64u_decode(sys.argv[2]))

payload = {k: v for k, v in receipt.items() if k != "attestation"}
digest = hashlib.sha256(canon(payload)).digest()

try:
    pub.verify(sig, digest)
    print(f"VALID — {receipt.get('ids', {}).get('run_id', '(no run_id)')}")
except Exception as e:
    print(f"INVALID — signature failed: {e}")
    sys.exit(1)

_p = receipt.get("policy", {})
_i = receipt.get("integrity", {})
_ids = receipt.get("ids", {})

print(f"Verdict: {_p.get('u11_auditor_verdict', '(no policy in this test receipt)')}")
print(f"Gate: {_p.get('gate_status', '(no policy)')} | Shelf: {_p.get('shelf', '(no policy)')}")
print(f"Trust scope: {receipt.get('trust_scope', '(none)')}")
print(f"Flight seq: {_i.get('flight_seq', _i.get('seq', '(none)'))} | Payload: {str(payload)[:60]}")