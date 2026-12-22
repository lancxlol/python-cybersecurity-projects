"""Review running process names for selected keywords (not malware detection)."""
import psutil

KEYWORDS = ("keylog", "keyboard", "hook", "spy", "logger")

def main() -> None:
    print("Reviewing process names. A keyword match is not proof of malicious activity.\n")
    matches = []

    for process in psutil.process_iter(["pid", "name"]):
        try:
            name = process.info.get("name") or ""
            lowered = name.casefold()
            found = [word for word in KEYWORDS if word in lowered]
            if found:
                matches.append((process.info["pid"], name, found))
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    if not matches:
        print("No process names matched the selected keywords.")
        return

    for pid, name, found in matches:
        print(f"PID {pid}: {name!r} — matched: {', '.join(found)}")
    print("\nCheck any results manually. Process names alone cannot identify malware.")

if __name__ == "__main__":
    main()
