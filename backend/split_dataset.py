import json
import random
from collections import defaultdict
from pathlib import Path

DATA_DIR = Path("data")
INPUT_FILE = DATA_DIR / "validated_dataset.jsonl"
SEED = 42

random.seed(SEED)

# Load validated examples
with INPUT_FILE.open("r", encoding="utf-8") as f:
    records = [json.loads(line) for line in f if line.strip()]

# Group examples by expected email category
groups = defaultdict(list)

for record in records:
    completion = record["completion"]

    category = completion.get("email_category", "Unknown")
    groups[category].append(record)

# Create stratified splits
development = []
validation = []
test = []

for category, examples in groups.items():
    random.shuffle(examples)

    n = len(examples)
    n_dev = round(n * 0.8)
    n_validation = round(n * 0.1)

    development.extend(examples[:n_dev])
    validation.extend(examples[n_dev:n_dev + n_validation])
    test.extend(examples[n_dev + n_validation:])

# Shuffle each resulting dataset
random.shuffle(development)
random.shuffle(validation)
random.shuffle(test)

splits = {
    "development": development,
    "validation": validation,
    "test": test,
}

for name, examples in splits.items():
    output_file = DATA_DIR / f"{name}_dataset.jsonl"

    with output_file.open("w", encoding="utf-8") as f:
        for example in examples:
            f.write(json.dumps(example, ensure_ascii=False) + "\n")

    print(f"{name.capitalize()}: {len(examples)} examples")

print(f"\nTotal: {sum(len(x) for x in splits.values())}")
print(f"Categories: {len(groups)}")
print(f"Random seed: {SEED}")