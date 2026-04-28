import hashlib
import argparse
import sys
import os
import json

def calculate_hash(file_path, algorithm, chunk_size=65536):
    """Calculates the hash of a file using the specified algorithm and chunking."""
    hash_obj = hashlib.new(algorithm)
    try:
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(chunk_size), b''):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()
    except (FileNotFoundError, PermissionError) as e:
        return f"Error: {str(e)}"

def process_path(target_path, algorithm, recursive=False):
    """Processes a file or directory and returns a dictionary of results."""
    results = {}
    if os.path.isfile(target_path):
        results[target_path] = calculate_hash(target_path, algorithm)
    elif os.path.isdir(target_path):
        if recursive:
            for root, dirs, files in os.walk(target_path):
                for file in files:
                    full_path = os.path.join(root, file)
                    results[full_path] = calculate_hash(full_path, algorithm)
        else:
            for entry in os.scandir(target_path):
                if entry.is_file():
                    results[entry.path] = calculate_hash(entry.path, algorithm)
    return results

def main():
    parser = argparse.ArgumentParser(description="A simple file integrity verifier.")
    parser.add_argument("path", help="Path to the file or directory to verify")
    parser.add_argument("-a", "--algorithm", default="sha256", 
                        choices=['md5', 'sha1', 'sha256', 'sha512'],
                        help="Hashing algorithm to use (default: sha256)")
    parser.add_argument("-c", "--check", help="Hash string to compare against (single file only)")
    parser.add_argument("-r", "--recursive", action="store_true", help="Recurse into subdirectories")
    parser.add_argument("-o", "--output", help="Export results to a file (txt or json)")

    args = parser.parse_args()

    if not os.path.exists(args.path):
        print(f"Error: '{args.path}' does not exist.")
        sys.exit(1)

    print(f"Processing {args.algorithm.upper()} for: {args.path}...")
    results = process_path(args.path, args.algorithm, args.recursive)

    if not results:
        print("No files found to process.")
        sys.exit(0)

    # Print results
    for path, res in results.items():
        print(f"{path}: {res}")

    # Integrity Check (Single file mode)
    if args.check and len(results) == 1:
        actual_hash = list(results.values())[0]
        if actual_hash.lower() == args.check.lower():
            print("\nSUCCESS: Hashes match!")
        else:
            print("\nFAILURE: Hashes do not match!")
            sys.exit(1)
    elif args.check:
        print("\nWarning: Hash check skipped. Check mode only works for single files.")

    # Export
    if args.output:
        try:
            if args.output.endswith('.json'):
                with open(args.output, 'w') as f:
                    json.dump(results, f, indent=4)
            else:
                with open(args.output, 'w') as f:
                    for path, res in results.items():
                        f.write(f"{path}: {res}\n")
            print(f"\nResults exported to: {args.output}")
        except Exception as e:
            print(f"\nError exporting: {e}")

if __name__ == "__main__":
    main()
