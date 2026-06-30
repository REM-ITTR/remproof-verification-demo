# REMProof™ Trust Authority — Public Verification Demo

This repository demonstrates how to verify AI and Bot Automation proof artifacts signed by the REMProof Trust Authority.

This is a verification-only repository.

It does NOT contain the REMProof enforcement engine or signing service.

---

## What This Demonstrates

- Pre-execution policy enforcement (recorded in ledger)
- Bot Automation Ledger (BAL) event artifacts
- SHA-256 manifest integrity validation
- Ed25519 cryptographic signature verification
- Certification by the REMProof Trust Authority

REMProof™ operates as an Automation Fingerprint Authority — certifying automated system behavior through cryptographic proof.

---

## Files Included

- sample_proof_pack.zip — Example signed proof artifact
- public_key.pem — REMProof Trust Authority public key (v1.0)
- verify.py — Standalone verification script

---

## How to Verify a Proof Artifact

Install dependency:

pip install cryptography

Run:

python verify.py sample_proof_pack.zip

Expected Output:

Manifest Integrity: VALID
Signature: VERIFIED ✅
Authority: REMProof Trust Authority
Signature Type: Ed25519
Key Version: v1.0

---

## What This Means

The artifact:

- Has not been modified
- Was signed by REMProof
- Represents enforceable automated behavior
- Can be independently verified

AI systems execute.
Execution requires control.
Control requires verification.

## Key: remproof-2026-06

Additional REMProof signing public key (Ed25519), published 2026-06.
Proof artifacts signed with key_id remproof-2026-06 verify against remproof_public_2026-06.pem.
