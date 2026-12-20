# Name: Sahil Raj
# Roll Number: 11250
# Unit: 1
# Question Number: 1.2

import re
import string

def audit_text(paragraph, password):
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    counts = {
        "Uppercase": sum(ch.isupper() for ch in paragraph),
        "Lowercase": sum(ch.islower() for ch in paragraph),
        "Digits": sum(ch.isdigit() for ch in paragraph),
        "Special symbols": sum(not ch.isalnum() and not ch.isspace() for ch in paragraph),
        "Spaces": sum(ch.isspace() for ch in paragraph),
    }

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in words]
    masked = re.sub(r"(\b[\w.])[A-Za-z0-9._%+-]*(@[\w.-]+\.[A-Za-z]{2,}\b)",
                    r"\1***\2", paragraph)
    masked = re.sub(r"\b(\d{2})\d{4,}(\d{2})\b", r"\1****\2", masked)

    rules = {
        "Length at least 10": len(password) >= 10,
        "Mixed uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }

    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    for label, count in counts.items():
        print(f"{label}: {count}")
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", reversed_words)
    print("Masked preview:", masked)
    print("\n--- PASSWORD POLICY ---")
    score = sum(rules.values())
    for rule, passed in rules.items():
        print(f"{rule}: {'PASS' if passed else 'FAIL'}")
    print(f"Password strength: {score}/5")

if __name__ == "__main__":
    paragraph = input("Enter a multi-word paragraph (press Enter for sample): ").strip()
    if not paragraph:
        paragraph = "Madam and level students study Python in 2026. Contact sahil@example.com or 9876543210!"
    password = input("Enter candidate password (press Enter for sample): ").strip()
    if not password:
        password = "Sahil@Python26"
    audit_text(paragraph, password)
