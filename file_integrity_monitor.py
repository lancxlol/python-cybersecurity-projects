"""Compare a file with a saved SHA-256 baseline."""
from pathlib import Path
import hashlib
import json
import argparse

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="File to monitor")
    parser.add_argument("--baseline", type=Path, default=Path("integrity_baseline.json"))
    args = parser.parse_args()

    path = args.file.expanduser()
    if not path.is_file():
        parser.error(f"File does not exist: {path}")

    current = sha256_file(path)
    baseline_file = args.baseline

    try:
        data = json.loads(baseline_file.read_text(encoding="utf-8"))
    except FileNotFoundError:
        data = {}
    except (OSError, json.JSONDecodeError) as error:
        parser.error(f"Cannot read baseline: {error}")

    key = str(path.resolve())
    if key not in data:
        data[key] = current
        baseline_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
        print("Baseline created. Run the command again later to compare.")
    elif data[key] == current:
        print("No change detected since the baseline was created.")
    else:
        print("CHANGE DETECTED: the file hash differs from the saved baseline.")
        print("This does not identify the cause of the change.")
        answer = input("Update the baseline to the current file? (y/N): ").strip().lower()
        if answer == "y":
            data[key] = current
            baseline_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
            print("Baseline updated.")

if __name__ == "__main__":
    main()
