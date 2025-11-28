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

    return {
        "md5": hashlib.md5(data).hexdigest(),
        "sha1": hashlib.sha1(data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest()
    }

def load_hashes(json_file="hashes.json"):
    if not os.path.exists(json_file):
        print("[ERROR] hashes.json not found! Run Task 1 first.")
        sys.exit(1)

    with open(json_file, "r") as f:
        return json.load(f)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python hash_task3.py <file_to_check>")
        sys.exit(1)

    filename = sys.argv[1]

    print(f"[+] Checking integrity of: {filename}")

    # Load original hashes
    original_hashes = load_hashes()

    # Compute new hashes
    new_hashes = compute_hashes(filename)

    # Compare
    if original_hashes == new_hashes:
        print("Integrity Check: PASS — File has NOT been modified.")
    else:
        print("Integrity Check: FAIL — File HAS been tampered!")
        print("\nOriginal hashes:")
        print(json.dumps(original_hashes, indent=4))
        print("\nNew hashes:")
        print(json.dumps(new_hashes, indent=4))