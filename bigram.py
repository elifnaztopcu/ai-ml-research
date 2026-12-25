"""An original, inspectable toy next-token probability model (not an LLM)."""
from collections import Counter, defaultdict
import re

START = "<START>"
END = "<END>"


def tokenize(sentence: str) -> list[str]:
    return re.findall(r"\w+|[^\w\s]", sentence.casefold())


class BigramModel:
    def __init__(self) -> None:
        self.transitions: dict[str, Counter[str]] = defaultdict(Counter)

    def fit(self, sentences: list[str]) -> None:
        self.transitions.clear()
        for sentence in sentences:
            tokens = [START, *tokenize(sentence), END]
            for previous, following in zip(tokens, tokens[1:]):
                self.transitions[previous][following] += 1

    def probabilities(self, previous: str) -> dict[str, float]:
        counts = self.transitions.get(previous, Counter())
        total = sum(counts.values())
        return {token: count / total for token, count in sorted(counts.items())} if total else {}

    def predict(self, previous: str) -> str | None:
        distribution = self.probabilities(previous)
        if not distribution:
            return None
        return min(distribution, key=lambda token: (-distribution[token], token))

    def generate(self, max_tokens: int = 12) -> list[str]:
        result = []
        previous = START
        for _ in range(max(0, max_tokens)):
            following = self.predict(previous)
            if following is None or following == END:
                break
            result.append(following)
            previous = following
        return result


if __name__ == "__main__":
    model = BigramModel()
    model.fit(["Students read notes", "Students read books", "Students solve problems", "Students read notes"])
    for word in (START, "students", "read", "unknown"):
        print(f"P(next | {word}) = {model.probabilities(word)}")
    print("Generated:", " ".join(model.generate()))
