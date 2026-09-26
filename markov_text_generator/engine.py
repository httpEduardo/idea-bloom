import random
import re
from collections import Counter, defaultdict

TOKEN_RE = re.compile(r"[a-z0-9']+")


def tokenize(text):
    return TOKEN_RE.findall(text.lower())


def build_chain(sentences):
    chain = defaultdict(Counter)
    for sentence in sentences:
        tokens = ["<s>"] + tokenize(sentence) + ["</s>"]
        for i in range(len(tokens) - 1):
            chain[tokens[i]][tokens[i + 1]] += 1
    return chain


def _weighted_choice(counter):
    total = sum(counter.values())
    roll = random.uniform(0, total)
    upto = 0
    for word, count in counter.items():
        upto += count
        if upto >= roll:
            return word
    return random.choice(list(counter.keys()))


def generate(chain, seed, length=30):
    if not chain:
        return ""
    tokens = tokenize(seed)
    current = tokens[-1] if tokens else "<s>"
    output = tokens[:]

    for _ in range(length):
        options = chain.get(current)
        if not options:
            current = "<s>"
            options = chain[current]
        next_word = _weighted_choice(options)
        if next_word == "</s>":
            break
        output.append(next_word)
        current = next_word
    return " ".join(output).strip()
