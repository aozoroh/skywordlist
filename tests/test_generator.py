import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from wordlist_generator import generate_words, write_wordlist


class WordlistGeneratorTests(unittest.TestCase):
    def test_password_mode_includes_common_words(self):
        words = generate_words("passwd", count=10)
        lowered = [word.lower() for word in words]
        self.assertGreaterEqual(len(words), 5)
        self.assertIn("password", lowered)

    def test_custom_mode_uses_extra_words(self):
        words = generate_words("custom", words=["alpha", "beta"], count=5)
        self.assertIn("alpha", words)
        self.assertIn("beta", words)

    def test_write_wordlist_creates_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = Path(tmpdir) / "wordlist.txt"
            write_wordlist(["one", "two"], output_path)
            self.assertTrue(output_path.exists())
            self.assertEqual(output_path.read_text(encoding="utf-8").splitlines(), ["one", "two"])

    def test_generate_words_creates_combined_variants(self):
        words = generate_words("custom", words=["alpha", "beta"], count=50)
        self.assertTrue(any(word.lower() == "alphabeta" for word in words))

    def test_full_mode_generates_many_candidates(self):
        words = generate_words("full", count=30)
        self.assertGreaterEqual(len(words), 20)
        self.assertIn("admin", [word.lower() for word in words])

    def test_realistic_modes_generate_expected_terms(self):
        password_words = generate_words("password_realistic", count=20)
        username_words = generate_words("username_realistic", count=20)
        email_words = generate_words("email_full", count=20)
        self.assertTrue(any("password" in word.lower() for word in password_words))
        self.assertTrue(any("admin" in word.lower() for word in username_words))
        self.assertTrue(any("support" in word.lower() for word in email_words))

    def test_custom_mode_uses_common_dictionary_terms(self):
        words = generate_words("custom", count=30)
        lowered = [word.lower() for word in words]
        self.assertTrue(any(term in lowered for term in ["password", "login", "admin", "welcome"]))


if __name__ == "__main__":
    unittest.main()
