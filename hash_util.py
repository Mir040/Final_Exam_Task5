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
        print("Usage: python hash_task1.py <filename>")
        sys.exit(1)

    filename = sys.argv[1]

    # Compute hashes
    hashes = compute_hashes(filename)

    # Save to JSON
    with open("hashes.json", "w") as f:
        json.dump(hashes, f, indent=4)

    print("[+] Hashes computed and saved to hashes.json")
