import csv
import json
from collections import Counter
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
INPUT_FILE = DATA_DIR / "brand_emails_synthetic.csv"
OUTPUT_FILE = DATA_DIR / "validated_dataset.jsonl"
INVALID_FILE = DATA_DIR / "invalid_rows.csv"

EXPECTED_FIELDS = {
    "email_category",
    "opportunity_summary",
    "brand_name",
    "proposed_budget",
    "deliverables",
    "platforms",
    "deadlines",
    "usage_rights",
    "exclusivity_terms",
    "payment_terms",
    "missing_information",
    "creator_fit_score",
    "risk_level",
    "risk_reasons",
    "recommended_action",
    "recommended_reply",
}


def parse_completion(raw):
    """Parse JSON, allowing Markdown code fences."""

    cleaned = raw.strip()

    if cleaned.startswith("```"):
        lines = cleaned.splitlines()

        # Remove opening and closing Markdown fences.
        if lines and lines[0].startswith("```"):
            lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        cleaned = "\n".join(lines).strip()

    return json.loads(cleaned)


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}"
        )

    valid_records = []
    invalid_records = []
    categories = Counter()

    with INPUT_FILE.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):
            try:
                completion = parse_completion(
                    row["enhanced_completion"]
                )

                if not isinstance(completion, dict):
                    raise ValueError("Completion is not a JSON object")

                missing_fields = EXPECTED_FIELDS - set(completion)

                if missing_fields:
                    raise ValueError(
                        f"Missing fields: {sorted(missing_fields)}"
                    )

                if not isinstance(completion["deliverables"], list):
                    raise ValueError("deliverables must be a list")

                if not isinstance(completion["platforms"], list):
                    raise ValueError("platforms must be a list")

                if not isinstance(completion["missing_information"], list):
                    raise ValueError("missing_information must be a list")

                if not isinstance(completion["risk_reasons"], list):
                    raise ValueError("risk_reasons must be a list")

                record = {
                    "source_row": row_number,
                    "prompt": row["enhanced_prompt"],
                    "completion": completion,
                }

                valid_records.append(record)
                categories[completion["email_category"]] += 1

            except Exception as error:
                invalid_records.append({
                    "source_row": row_number,
                    "error": str(error),
                    "completion": row.get("enhanced_completion", ""),
                })

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for record in valid_records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    with INVALID_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["source_row", "error", "completion"],
        )
        writer.writeheader()
        writer.writerows(invalid_records)

    print("\nDATASET VALIDATION")
    print("------------------")
    print(f"Total valid records:   {len(valid_records)}")
    print(f"Invalid records:       {len(invalid_records)}")

    print("\nCATEGORY DISTRIBUTION")
    for category, count in categories.most_common():
        print(f"{category}: {count}")

    print("\nOUTPUT FILES")
    print(f"Validated data: {OUTPUT_FILE}")
    print(f"Invalid records: {INVALID_FILE}")


if __name__ == "__main__":
    main()
