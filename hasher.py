import hashlib
import argparse
import sys
import os

def calculate_hash(file_path, algorithm, chunk_size=65536):
    """Calculates the hash of a file using the specified algorithm and chunking."""
    hash_obj = hashlib.new(algorithm)
    try:
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(chunk_size), b''):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied for '{file_path}'.")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="A simple file integrity verifier.")
    parser.add_argument("file", help="Path to the file to verify")
    parser.add_argument("-a", "--algorithm", default="sha256", 
                        choices=['md5', 'sha1', 'sha256', 'sha512'],
                        help="Hashing algorithm to use (default: sha256)")
    parser.add_argument("-c", "--check", help="Hash string to compare against")

    args = parser.parse_args()

    if not os.path.isfile(args.file):
        print(f"Error: '{args.file}' is not a valid file.")
        sys.exit(1)

    print(f"Calculating {args.algorithm.upper()} for: {args.file}...")
    result = calculate_hash(args.file, args.algorithm)
    print(f"Result: {result}")

    if args.check:
        if result.lower() == args.check.lower():
            print("SUCCESS: Hashes match!")
        else:
            print("FAILURE: Hashes do not match!")
            sys.exit(1)

if __name__ == "__main__":
    main()
