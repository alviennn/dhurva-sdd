"""Evaluate the ticket routing candidate and its train-majority baseline."""
import argparse
import csv
import json
import math
import re
from collections import Counter
from pathlib import Path


DATA = Path(__file__).parent / "data" / "tickets-v1.csv"
LABELS = ("akses", "tagihan")
MIN_ACCURACY = 0.75
MIN_GAIN = 0.25
MIN_RECALL = 0.50


def tokens(text):
    return tuple(re.findall(r"[^\W\d_]+", text.casefold()))


def load_splits(path):
    splits = {"train": [], "golden": []}
    ids = set()
    texts = set()
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["id", "split", "text", "label"]:
            raise ValueError("unexpected data columns")
        for row in reader:
            if None in row or not all(row.values()):
                raise ValueError(f"invalid row {reader.line_num}")
            ticket_id = row["id"].strip()
            words = tokens(row["text"])
            if not ticket_id or not words or row["split"] not in splits or row["label"] not in LABELS:
                raise ValueError(f"invalid ticket at row {reader.line_num}")
            if ticket_id in ids or words in texts:
                raise ValueError(f"duplicate ID or text at row {reader.line_num}")
            ids.add(ticket_id)
            texts.add(words)
            splits[row["split"]].append((words, row["label"]))
    for name, records in splits.items():
        if {label for _, label in records} != set(LABELS):
            raise ValueError(f"missing class in {name}")
    return splits["train"], splits["golden"]


class TicketClassifier:
    def __init__(self, train):
        self.classes = Counter(label for _, label in train)
        self.words = {label: Counter() for label in LABELS}
        for words, label in train:
            self.words[label].update(words)
        self.vocabulary = set().union(*self.words.values())
        self.denominators = {
            label: counts.total() + len(self.vocabulary)
            for label, counts in self.words.items()
        }
        self.majority = max(LABELS, key=self.classes.get)

    def predict(self, words):
        def log_score(label):
            # All classes share the same prior denominator.
            score = math.log(self.classes[label])
            for word in words:
                if word in self.vocabulary:
                    score += math.log((self.words[label][word] + 1) / self.denominators[label])
            return score

        return max(LABELS, key=log_score)


def evaluate(candidate):
    train, golden = load_splits(DATA)
    model = TicketClassifier(train)
    totals = Counter()
    correct = Counter()
    for words, label in golden:
        prediction = model.predict(words) if candidate == "bayes" else model.majority
        totals[label] += 1
        correct[label] += prediction == label
    accuracy = correct.total() / len(golden)
    baseline_accuracy = totals[model.majority] / len(golden)
    gain = accuracy - baseline_accuracy
    recall = {label: correct[label] / totals[label] for label in LABELS}
    return {
        "dataset": DATA.name, "candidate": candidate, "train_count": len(train),
        "golden_count": len(golden), "majority_label": model.majority,
        "correct_by_class": dict(correct), "golden_by_class": dict(totals),
        "accuracy": accuracy, "baseline_accuracy": baseline_accuracy,
        "gain": gain, "recall": recall,
        "accepted": accuracy >= MIN_ACCURACY and gain >= MIN_GAIN and min(recall.values()) >= MIN_RECALL,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", choices=("bayes", "majority"), default="bayes")
    report = evaluate(parser.parse_args().candidate)
    print(json.dumps(report, sort_keys=True))
    raise SystemExit(0 if report["accepted"] else 1)
