import argparse
from pathlib import Path
from typing import Iterable, List, Optional


MODES = {
    "passwd": [
        "password",
        "Password123",
        "qwerty",
        "letmein",
        "welcome",
        "admin",
        "secret",
        "login",
        "123456",
        "pass123",
        "summer2024",
        "winter2024",
        "welcome123",
        "passw0rd",
        "iloveyou",
        "monkey",
        "dragon",
        "football",
        "mypassword",
        "sunshine",
        "hello123",
        "trustno1",
        "changeme",
    ],
    "user": [
        "admin",
        "root",
        "test",
        "guest",
        "user",
        "administrator",
        "developer",
        "operator",
        "manager",
        "sysadmin",
        "support",
        "service",
        "webmaster",
        "devops",
        "analyst",
    ],
    "email": [
        "admin",
        "support",
        "contact",
        "sales",
        "info",
        "help",
        "backup",
        "dev",
        "hr",
        "ops",
        "noreply",
        "security",
        "team",
        "office",
        "mail",
        "service",
        "alert",
        "notify",
        "report",
        "login",
    ],
    "path": [
        "admin",
        "login",
        "dashboard",
        "panel",
        "api",
        "upload",
        "backup",
        "config",
        "wp-admin",
        "phpmyadmin",
        "uploads",
        "v1",
        "public",
        "private",
        "cms",
        "portal",
    ],
    "subdomain": [
        "www",
        "mail",
        "login",
        "admin",
        "api",
        "ftp",
        "dev",
        "staging",
        "test",
        "blog",
        "cdn",
        "portal",
        "app",
        "mobile",
        "secure",
        "assets",
    ],
    "common": [
        "admin",
        "login",
        "root",
        "user",
        "test",
        "guest",
        "service",
        "support",
        "mail",
        "backup",
        "api",
        "dev",
        "ops",
        "portal",
        "panel",
        "dashboard",
        "server",
        "cloud",
    ],
    "full": [
        "admin",
        "root",
        "user",
        "guest",
        "support",
        "service",
        "mail",
        "login",
        "password",
        "secret",
        "backup",
        "test",
        "dev",
        "ops",
        "api",
        "panel",
        "portal",
    ],
    "password_realistic": [
        "Password123",
        "Welcome2024",
        "Summer2024",
        "Winter2024",
        "MyPassword",
        "Admin@2024",
        "Secret123",
        "Sunshine1",
        "TrustNo1",
        "Password1",
        "Qwerty123",
        "LetMeIn",
        "Welcome1",
        "ChangeMe",
        "HelloWorld123",
    ],
    "username_realistic": [
        "admin",
        "administrator",
        "root",
        "user",
        "guest",
        "support",
        "service",
        "devops",
        "developer",
        "operator",
        "manager",
        "sysadmin",
        "webmaster",
        "analyst",
    ],
    "email_full": [
        "admin",
        "support",
        "contact",
        "sales",
        "info",
        "help",
        "security",
        "team",
        "office",
        "noreply",
        "service",
        "alert",
        "notify",
        "report",
        "dev",
    ],
    "company": [
        "company",
        "corp",
        "admin",
        "support",
        "sales",
        "service",
        "team",
        "office",
        "hq",
        "cloud",
        "portal",
        "network",
    ],
    "mixed_full": [
        "admin",
        "root",
        "user",
        "support",
        "service",
        "password",
        "secret",
        "login",
        "mail",
        "backup",
        "api",
        "dev",
        "ops",
        "portal",
        "panel",
    ],
    "custom": [],
}


def _normalize_words(words: Optional[Iterable[str]]) -> List[str]:
    if not words:
        return []
    normalized = []
    for word in words:
        if not word:
            continue
        cleaned = str(word).strip()
        if cleaned:
            normalized.append(cleaned)
    return normalized


def _derive_variations(base_word: str) -> List[str]:
    word = base_word.strip()
    if not word:
        return []

    clean_word = ''.join(ch for ch in word if ch.isalnum())
    variants = {
        word,
        word.lower(),
        word.capitalize(),
        word.upper(),
        f"{word}123",
        f"{word}2024",
        f"{word}_123",
        f"{word}!",
        f"{word}@2024",
        f"{word}2025",
        f"{clean_word}123",
        f"{clean_word}2024",
        f"{clean_word}_2024",
        f"{clean_word}!",
        f"{clean_word}@2024",
        f"{clean_word}2025",
        f"{clean_word}01",
        f"{clean_word}99",
        f"{clean_word}2023",
        f"{clean_word}2026",
        f"{clean_word}@@",
        f"{clean_word}_admin",
        f"{clean_word}_user",
        f"{clean_word}_pass",
    }

    if any(ch.isdigit() for ch in word):
        variants.add(word.replace("2024", "2025"))

    return list(variants)


def _create_combined_variants(words: List[str]) -> List[str]:
    combined = []
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            left = words[i]
            right = words[j]
            if not left or not right:
                continue
            combined.append(f"{left}{right}")
            combined.append(f"{left}_{right}")
            combined.append(f"{left}-{right}")
            combined.append(f"{left}{right}123")
            combined.append(f"{left}{right}2024")
            combined.append(f"{left}_{right}_2024")
            combined.append(f"{left}{right}@2024")
            combined.append(f"{left}_{right}_pass")
            combined.append(f"{left}{right}01")
            combined.append(f"{left}{right}99")
    return combined


def generate_words(mode: str = "passwd", *, count: int = 100, words: Optional[Iterable[str]] = None) -> List[str]:
    mode_key = (mode or "passwd").lower()
    base_words = _normalize_words(words)

    if mode_key == "custom":
        base_words = base_words or ["custom", "example"]
        base_words = base_words + [
            "password", "login", "admin", "welcome", "secret", "guest",
            "support", "service", "mail", "backup", "api", "dev", "ops"
        ]
    elif mode_key in {"full", "password_realistic", "username_realistic", "email_full", "company", "mixed_full"}:
        base_words = base_words + list(MODES[mode_key])
    else:
        preset_words = MODES.get(mode_key, MODES["passwd"])
        base_words = base_words + list(preset_words)

    generated: List[str] = []
    seen = set()

    for word in base_words:
        if word not in seen:
            seen.add(word)
            generated.append(word)

    if len(base_words) >= 2:
        for first in base_words[:3]:
            for second in base_words[1:4]:
                if first == second:
                    continue
                combo = f"{first}{second}".lower()
                if combo not in seen:
                    seen.add(combo)
                    generated.append(combo)
                    if len(generated) >= count:
                        return generated[:count]

    for word in base_words:
        for variant in _derive_variations(word):
            if variant not in seen:
                seen.add(variant)
                generated.append(variant)
                if len(generated) >= count:
                    return generated[:count]

    for combo in _create_combined_variants(base_words):
        if combo not in seen:
            seen.add(combo)
            generated.append(combo)
            if len(generated) >= count:
                return generated[:count]

    if len(base_words) >= 2:
        for first in base_words[:2]:
            for second in base_words[1:3]:
                direct_combo = f"{first}{second}".lower()
                if direct_combo not in seen:
                    seen.add(direct_combo)
                    generated.append(direct_combo)
                    if len(generated) >= count:
                        return generated[:count]

    if len(generated) < count:
        for number in range(1000, 1000 + count * 10):
            candidate = f"word{number}"
            if candidate not in seen:
                seen.add(candidate)
                generated.append(candidate)
                if len(generated) >= count:
                    break

    if len(generated) < count:
        for suffix in ["123", "2024", "2025", "!", "@123", "_pass", "_admin", "_2024"]:
            for candidate in generated[:count]:
                if len(generated) >= count:
                    break
                extra = f"{candidate}{suffix}"
                if extra not in seen:
                    seen.add(extra)
                    generated.append(extra)

    return generated[:count]


def write_wordlist(words: Iterable[str], output_path: str | Path) -> Path:
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join(str(word) for word in words if str(word).strip()) + "\n"
    output.write_text(content, encoding="utf-8")
    return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a wordlist with several built-in modes")
    parser.add_argument("mode", nargs="?", default="passwd", choices=list(MODES.keys()) + ["custom"], help="Generator mode")
    parser.add_argument("--output", "-o", default="wordlist.txt", help="File to write the generated wordlist")
    parser.add_argument("--count", "-c", type=int, default=100, help="Number of words to generate")
    parser.add_argument("--words", "-w", nargs="+", default=None, help="Extra words to include")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.count <= 0:
        raise SystemExit("--count must be greater than 0")

    words = generate_words(args.mode, count=args.count, words=args.words)
    target = write_wordlist(words, args.output)
    print(f"Generated {len(words)} words in {target}")


if __name__ == "__main__":
    main()
