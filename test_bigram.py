import unittest
from bigram import BigramModel, START, tokenize


class BigramTests(unittest.TestCase):
    def setUp(self):
        self.model = BigramModel()
        self.model.fit(["Students read notes", "Students read books", "Students solve problems", "Students read notes"])

    def test_tokenization(self):
        self.assertEqual(tokenize("Merhaba, DÜNYA!"), ["merhaba", ",", "dünya", "!"])

    def test_conditional_probabilities(self):
        self.assertEqual(self.model.probabilities("students"), {"read": .75, "solve": .25})
        self.assertAlmostEqual(sum(self.model.probabilities("read").values()), 1.0)

    def test_unknown_token(self):
        self.assertIsNone(self.model.predict("unseen"))

    def test_tie_is_deterministic(self):
        self.model.fit(["beta", "alpha"])
        self.assertEqual(self.model.predict(START), "alpha")

    def test_generation(self):
        self.assertEqual(self.model.generate(), ["students", "read", "notes"])
        self.assertEqual(self.model.generate(1), ["students"])
        self.assertEqual(self.model.generate(0), [])

    def test_refit_resets_counts(self):
        self.model.fit(["fresh"])
        self.assertEqual(self.model.generate(), ["fresh"])


if __name__ == "__main__":
    unittest.main()
