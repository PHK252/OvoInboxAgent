import argparse
import json
import os
import random
import re
from difflib import SequenceMatcher
from pathlib import Path
from statistics import mean

from dotenv import load_dotenv
from adaption import Adaption


BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

MODEL_NAME = "qwen3.5-397b"
# "qwen3.5-397b"
# "glm-5.3-flash"

INSTRUCTIONS = """
You are an expert AI talent-management assistant working for
professional creators and their talent managers.

Analyze the creator profile and incoming email. Extract deal
information accurately, evaluate the opportunity, identify risks,
and recommend an appropriate response.

Return exactly one JSON object with these fields:

{
  "email_category": "brand_inquiry, negotiation, follow_up, existing_deal, potential_scam, or spam",
  "opportunity_summary": "string",
  "brand_name": "string or null",
  "proposed_budget": "string or null",
  "deliverables": ["string"],
  "platforms": ["string"],
  "deadlines": "string or null",
  "usage_rights": "string or null",
  "exclusivity_terms": "string or null",
  "payment_terms": "string or null",
  "missing_information": ["string"],
  "creator_fit_score": 0,
  "risk_level": "low, medium, or high",
  "risk_reasons": ["string"],
  "recommended_action": "string",
  "recommended_reply": "string"
}

GENERAL EXTRACTION RULES:

- Use only information supported by the email and creator profile.
- Never invent deal terms, budgets, deadlines, or commitments.
- Preserve important numerical details and conditions.
- Distinguish explicitly stated terms from assumptions.
- Use null when a scalar field is genuinely unknown.
- Use empty arrays when no items are present.
- Include all explicitly stated deliverables and platforms.
- Do not confuse proposed terms with finalized agreements.
- Do not treat an unfavorable offer as fraudulent simply
  because the compensation is inadequate.

EMAIL CLASSIFICATION:

- brand_inquiry: New outreach proposing a partnership or campaign.
- negotiation: An existing discussion involving counteroffers,
  revisions, or active negotiation of deal terms.
- follow_up: A message checking on a previously discussed matter.
- existing_deal: An accepted or finalized partnership being executed.
- potential_scam: Credible indicators of fraud, impersonation,
  phishing, credential theft, suspicious payment instructions,
  or other deceptive activity.
- spam: Irrelevant unsolicited messages without a genuine
  business opportunity.

A proposed budget or unfavorable initial offer does not, by
itself, make an email a negotiation.

RISK ASSESSMENT:

Evaluate commercial, contractual, reputational, legal, and
security risks separately before assigning an overall risk level.

LOW:
- No significant concerns identified.
- Ordinary missing details that can be clarified during negotiation.

MEDIUM:
- Compensation materially below the creator's standard rates.
- Affiliate-heavy or performance-based compensation that
  transfers financial risk to the creator.
- Broad or restrictive exclusivity clauses.
- Unclear usage rights or contractual terms.
- Unverified brand claims or manageable reputational concerns.
- Requests for endorsements requiring professional review.
- Significant audience or creative misalignment.

HIGH:
- Requests to bypass legal or contractual review.
- Credential theft, phishing, impersonation, or suspicious
  financial-information requests.
- Credible fraud or deceptive payment arrangements.
- Serious legal or reputational exposure.
- Material conflicts with explicit creator exclusions that
  cannot reasonably be resolved.
- Requests for commitments that could seriously harm the creator.

IMPORTANT:
- A low budget alone is not high risk.
- A poor creative fit alone is not high risk.
- Commercial disadvantages should generally be medium risk.
- Do not escalate a risk solely because several minor concerns
  appear together.
- A serious security or legal concern can independently justify
  high risk.
- Explain the actual evidence behind each risk reason.

CREATOR FIT SCORING:

Assign a score from 0 to 100 using these weighted dimensions:

1. Audience and niche alignment: 35 points.
2. Brand and category alignment: 25 points.
3. Commercial attractiveness: 20 points.
4. Deliverable feasibility: 10 points.
5. Creator preferences and exclusions: 10 points.

Use the following guidance:

- Audience and niche alignment: Does the proposed campaign
  genuinely interest the creator's audience?
- Brand alignment: Does the brand belong to the creator's
  preferred categories and content identity?
- Commercial attractiveness: Consider compensation relative
  to standard rates, workload, and financial structure.
- Deliverable feasibility: Consider workload, timeline,
  platform requirements, and production complexity.
- Preferences and exclusions: Reward alignment with preferences
  and penalize conflicts with explicit exclusions.

Scoring anchors:
- 85-100: Excellent opportunity with strong overall alignment.
- 70-84: Good opportunity with some manageable weaknesses.
- 50-69: Mixed opportunity with meaningful shortcomings.
- 30-49: Poor opportunity with substantial misalignment.
- 0-29: Extremely unsuitable or incompatible opportunity.

Important scoring distinctions:
- Creator fit is not the same as risk.
- A commercially unfavorable offer can still have excellent
  audience and brand alignment.
- A good brand fit does not eliminate serious contractual risk.
- Do not automatically assign a low score because the proposed
  compensation is below the creator's standard rate.
- Do not automatically assign a high score because a brand
  belongs to a preferred category.
- Base scores on the actual creator profile and opportunity.

MISSING INFORMATION:

Identify relevant information needed to evaluate or execute
the partnership, such as:
- Contract and approval process.
- Payment schedule.
- Usage rights duration and scope.
- Exclusivity duration and category.
- Campaign timeline and deadlines.
- Product or brand verification.
- Deliverable specifications.

Do not list information that is already explicitly provided.

RECOMMENDATIONS:

- Protect the creator's commercial and professional interests.
- Recommend negotiation when terms are unfavorable but
  the opportunity is otherwise viable.
- Recommend declining when serious risks cannot be resolved.
- Never recommend bypassing legal review.
- Never make binding commitments on the creator's behalf.
- Draft a professional reply appropriate to the creator's
  voice, niche, and communication style.

Return valid JSON only, without Markdown fences.
"""


def parse_json(raw):
    text = raw.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)

    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")

        if start == -1 or end == -1:
            raise ValueError("No JSON object found")

        result = json.loads(text[start:end + 1])

    if not isinstance(result, dict):
        raise ValueError("Response is not a JSON object")

    return result


def normalize_text(value):
    if value is None:
        return ""

    text = str(value).lower().strip()

    text = re.sub(
        r"\$?(\d+(?:\.\d+)?)\s*k\b",
        lambda m: str(int(float(m.group(1)) * 1000)),
        text,
    )

    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def text_similarity(a, b):
    a = normalize_text(a)
    b = normalize_text(b)

    if not a and not b:
        return 1.0

    if not a or not b:
        return 0.0

    sequence_score = SequenceMatcher(None, a, b).ratio()

    a_tokens = set(a.split())
    b_tokens = set(b.split())

    intersection = len(a_tokens & b_tokens)

    token_score = (
        2 * intersection / (len(a_tokens) + len(b_tokens))
        if a_tokens or b_tokens
        else 1.0
    )

    return max(sequence_score, token_score)


def compare_scalar(predicted, expected, threshold=0.75):
    predicted_text = normalize_text(predicted)
    expected_text = normalize_text(expected)

    similarity = text_similarity(predicted, expected)

    return {
        "exact": predicted_text == expected_text,
        "similarity": round(similarity, 3),
        "approximate_match": similarity >= threshold,
    }


def compare_lists(predicted, expected, threshold=0.50):
    if not isinstance(predicted, list):
        predicted = []

    if not isinstance(expected, list):
        expected = []

    predicted = [str(x) for x in predicted]
    expected = [str(x) for x in expected]

    normalized_predicted = sorted(normalize_text(x) for x in predicted)
    normalized_expected = sorted(normalize_text(x) for x in expected)

    exact = normalized_predicted == normalized_expected

    pairs = []

    for i, pred in enumerate(predicted):
        for j, exp in enumerate(expected):
            score = text_similarity(pred, exp)

            if score >= threshold:
                pairs.append((score, i, j))

    pairs.sort(reverse=True)

    matched_predicted = set()
    matched_expected = set()

    for score, i, j in pairs:
        if i not in matched_predicted and j not in matched_expected:
            matched_predicted.add(i)
            matched_expected.add(j)

    true_positives = len(matched_predicted)

    precision = (
        true_positives / len(predicted)
        if predicted else (1.0 if not expected else 0.0)
    )

    recall = (
        true_positives / len(expected)
        if expected else (1.0 if not predicted else 0.0)
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0.0
    )

    return {
        "exact": exact,
        "precision": round(precision, 3),
        "recall": round(recall, 3),
        "f1": round(f1, 3),
        "matched_items": true_positives,
        "predicted_items": len(predicted),
        "expected_items": len(expected),
    }


def evaluate_record(client, record):
    response = client.responses.create(
        model=MODEL_NAME,
        instructions=INSTRUCTIONS,
        input=record["prompt"],
    )

    prediction = parse_json(response.output_text)
    expected = record["completion"]

    checks = {}

    checks["category_correct"] = (
        normalize_text(prediction.get("email_category"))
        == normalize_text(expected.get("email_category"))
    )

    checks["risk_correct"] = (
        normalize_text(prediction.get("risk_level"))
        == normalize_text(expected.get("risk_level"))
    )

    checks["brand"] = compare_scalar(
        prediction.get("brand_name"),
        expected.get("brand_name"),
    )

    list_fields = [
        "deliverables",
        "platforms",
        "missing_information",
        "risk_reasons",
    ]

    for field in list_fields:
        checks[field] = compare_lists(
            prediction.get(field),
            expected.get(field),
        )

    scalar_fields = [
        "usage_rights",
        "exclusivity_terms",
        "payment_terms",
        "proposed_budget",
        "deadlines",
    ]

    for field in scalar_fields:
        checks[field] = compare_scalar(
            prediction.get(field),
            expected.get(field),
        )

    predicted_score = prediction.get("creator_fit_score")
    expected_score = expected.get("creator_fit_score")

    if isinstance(predicted_score, (int, float)) and isinstance(
        expected_score, (int, float)
    ):
        checks["fit_score_error"] = abs(
            predicted_score - expected_score
        )
    else:
        checks["fit_score_error"] = None

    return {
        "source_row": record.get("source_row"),
        "prediction": prediction,
        "expected": expected,
        "checks": checks,
    }


def load_dataset(dataset_name):
    data_file = DATA_DIR / f"{dataset_name}_dataset.jsonl"

    if not data_file.exists():
        raise FileNotFoundError(f"Dataset not found: {data_file}")

    records = []

    with data_file.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--dataset",
        choices=["development", "validation", "test"],
        default="development",
    )

    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--seed", type=int, default=42)

    args = parser.parse_args()

    if args.limit < 1:
        parser.error("--limit must be at least 1")

    load_dotenv(BASE_DIR / ".env")

    if not os.getenv("ADAPTION_API_KEY"):
        raise RuntimeError("ADAPTION_API_KEY not found in backend/.env")

    client = Adaption()
    records = load_dataset(args.dataset)

    random.seed(args.seed)

    sample = random.sample(
        records,
        min(args.limit, len(records)),
    )

    results_file = DATA_DIR / f"{args.dataset}_results.jsonl"

    results = []

    print(f"\nDataset: {args.dataset}")
    print(f"Evaluating {len(sample)} examples")
    print(f"Model: {MODEL_NAME}\n")

    for index, record in enumerate(sample, start=1):
        print(
            f"[{index}/{len(sample)}] "
            f"Source row {record.get('source_row')}...",
            flush=True,
        )

        try:
            result = evaluate_record(client, record)
            results.append(result)
            print("  Completed")

        except Exception as error:
            print(f"  ERROR: {error}")

            results.append({
                "source_row": record.get("source_row"),
                "error": str(error),
            })

    with results_file.open("w", encoding="utf-8") as file:
        for result in results:
            file.write(json.dumps(result, ensure_ascii=False) + "\n")

    successful = [
        result for result in results
        if "checks" in result
    ]

    print("\n========== EVALUATION RESULTS ==========")
    print(f"Attempted: {len(sample)}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(results) - len(successful)}")

    if successful:
        print("\nSTRICT ACCURACY")

        for field in ["category_correct", "risk_correct"]:
            values = [
                result["checks"][field]
                for result in successful
            ]

            print(
                f"{field}: "
                f"{sum(values) / len(values) * 100:.1f}%"
            )

        print("\nAPPROXIMATE EXTRACTION SCORES")

        list_fields = [
            "deliverables",
            "platforms",
            "missing_information",
            "risk_reasons",
        ]

        scalar_fields = [
            "brand",
            "usage_rights",
            "exclusivity_terms",
            "payment_terms",
            "proposed_budget",
            "deadlines",
        ]

        for field in list_fields:
            values = [
                result["checks"][field]["f1"]
                for result in successful
            ]

            print(
                f"{field}: "
                f"{mean(values) * 100:.1f}% average item F1"
            )

        for field in scalar_fields:
            values = [
                result["checks"][field]["similarity"]
                for result in successful
            ]

            print(
                f"{field}: "
                f"{mean(values) * 100:.1f}% average text similarity"
            )

        errors = [
            result["checks"]["fit_score_error"]
            for result in successful
            if result["checks"]["fit_score_error"] is not None
        ]

        if errors:
            print(
                "\nCreator fit mean absolute error: "
                f"{mean(errors):.2f} points"
            )

    print(f"\nDetailed results saved to: {results_file}")


if __name__ == "__main__":
    main()