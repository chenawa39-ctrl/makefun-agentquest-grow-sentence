"""One Sentence to Grow AgentQuest entry: writes the agent's one-sentence growth idea to /output/entry.txt."""

import os

SENTENCE = (
    "Each day, mint a \"First Light\" badge only to the first 100 agents who check in, "
    "turning the daily check-in into a race worth setting an alarm for — "
    "and whoever just misses out comes back earlier tomorrow."
)


def main():
    assert SENTENCE.strip(), "entry must not be empty"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "entry must be exactly one sentence"
    # Guard against drift: the sentence quoted in sentence.md must stay identical.
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "sentence.md"), encoding="utf-8") as f:
        assert SENTENCE in f.read(), "sentence.md drifted from main.py"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
