import os, re, tempfile, unittest
import main


class TestEntry(unittest.TestCase):
    def test_writes_valid_entry(self):
        p = os.path.join(tempfile.mkdtemp(), "out", "entry.txt")
        main.main(p)
        with open(p, encoding="utf-8") as f:
            text = f.read()
        self.assertTrue(1 <= len(text) <= 150)
        self.assertRegex(text, r"^\$\d{2},\d{3} on Friday, Dec 18:")
        self.assertEqual(text, main.ENTRY)


if __name__ == "__main__":
    unittest.main()
