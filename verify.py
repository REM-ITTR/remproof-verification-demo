import zipfile
import hashlib
import sys
from cryptography.hazmat.primitives.serialization import load_pem_public_key
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.exceptions import InvalidSignature

if len(sys.argv) != 2:
    print("Usage: python verify.py <proof_pack.zip>")
    sys.exit(1)

zip_path = sys.argv[1]

with zipfile.ZipFile(zip_path, 'r') as z:
    events = z.read("events.jsonl")
    manifest = z.read("manifest.sha256").decode().strip()
    signature = z.read("signature.ed25519")

calculated_hash = hashlib.sha256(events).hexdigest()

if calculated_hash not in manifest:
    print("Manifest Integrity: INVALID ❌")
    sys.exit(1)

print("Manifest Integrity: VALID")

with open("public_key.pem", "rb") as f:
    public_key = load_pem_public_key(f.read())

try:
    public_key.verify(signature, events)
    print("Signature: VERIFIED ✅")
    print("Authority: REMProof Trust Authority")
    print("Signature Type: Ed25519")
    print("Key Version: v1.0")
except InvalidSignature:
    print("Signature: INVALID ❌")
