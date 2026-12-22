"""Local password-strength demonstration and tiny sample wordlist comparison.

Do not enter a real or reused password. This demo does not store passwords.
"""
import getpass
import hashlib
import secrets
import string

SAMPLE_WORDS = (
    "password", "123456", "letmein", "qwerty", "admin",
    "welcome", "dragon", "iloveyou", "football", "monkey"
)

def strength_feedback(password: str) -> tuple[int, list[str]]:
    score = 0
    notes = []
    if len(password) >= 12:
        score += 1
    else:
        notes.append("Try a longer passphrase (12+ characters is a useful starting point).")
    if any(ch.islower() for ch in password):
        score += 1
    if any(ch.isupper() for ch in password):
        score += 1
    if any(ch.isdigit() for ch in password):
        score += 1
    if any(ch in string.punctuation for ch in password):
        score += 1
    if len(set(password)) < max(1, len(password) // 2):
        notes.append("There are many repeated characters.")
    return score, notes

def main() -> None:
    print("Use a made-up test password, not a password you actually use.")
    password = getpass.getpass("Test password: ")
    score, notes = strength_feedback(password)
    labels = {0: "Very limited", 1: "Basic", 2: "Basic", 3: "Moderate", 4: "Stronger", 5: "More varied"}
    print(f"Composition score: {score}/5 — {labels[score]}")
    for note in notes:
        print(f"- {note}")

    print("\nOptional demonstration: compare the test value with a tiny built-in sample list.")
    if input("Run local sample comparison? (y/N): ").strip().lower() == "y":
        target = hashlib.sha256(password.encode("utf-8")).digest()
        match = next((word for word in SAMPLE_WORDS
                      if secrets.compare_digest(
                          hashlib.sha256(word.encode("utf-8")).digest(), target
                      )), None)
        print(f"Sample match: {match!r}" if match else "No match in this tiny sample list.")
    print("This is not a secure password-storage system or a full password audit.")

if __name__ == "__main__":
    main()
