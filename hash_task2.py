import hashlib
import json
import sys
import os

def compute_hashes(filename):
    if not os.path.exists(filename):
        print(f"[ERROR] File not found: {filename}")
        sys.exit(1)

    with open(filename, "rb") as f:
        data = f.read()

    hashes = {
        "md5": hashlib.md5(data).hexdigest(),
        "sha1": hashlib.sha1(data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest()
    }

    return hashes


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python hash_task2.py <tampered_file>")
        sys.exit(1)

    filename = sys.argv[1]

    tampered_hashes = compute_hashes(filename)

    print("[+] Recomputed hashes for tampered file:")
    print(json.dumps(tampered_hashes, indent=4))