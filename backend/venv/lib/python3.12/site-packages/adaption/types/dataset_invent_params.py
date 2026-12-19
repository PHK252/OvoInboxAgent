# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["DatasetInventParams", "Translate", "Localize", "LocalizePair", "LanguageExpansion", "LanguageExpansionPair"]


class DatasetInventParams(TypedDict, total=False):
    name: str
    """Display name for the invented dataset."""

    training_type: Literal["instruction_dataset", "preference_pairs"]
    """Shape of the generated data — the same field and values as `datasets.adapt`.

    `instruction_dataset` produces prompt/completion rows; `preference_pairs`
    produces ranked completion pairs. Note this is the shape of the DATA, not the
    training method (elsewhere `training_type` means LoRA vs full fine-tuning).
    Defaults to `instruction_dataset`. The download carries the generated text in
    `enhanced_prompt` / `enhanced_completion`; `original_*` are null, since invented
    data has no source rows it was derived from.
    """

    domains: SequenceNotStr[str]
    """Domain codes to generate from, e.g.

    `medical`. Optional: omit it and the domains come from the parents of your
    `subdomains`, or — when `subdomains` is omitted too — are inferred from
    `dataset_prompt`. When you do supply it, it is authoritative: inference is
    skipped, and a subdomain naming a domain that is not listed here is rejected
    rather than silently added. Retrieve the valid codes from
    `GET /datasets/invent/domains`.
    """

    subdomains: SequenceNotStr[str]
    """Narrow generation to specific subdomains, as `domain.subdomain` codes e.g.

    `medical.symptoms_diagnosis`. Qualified by their domain because a bare code can
    belong to more than one (`wildlife` sits under both agriculture and animal
    nature). Requested domains with no subdomain listed here are generated across
    all of theirs. Optional: with neither this nor `domains`, the taxonomy is
    inferred from `dataset_prompt`. Supplying it disables that inference. Retrieve
    the valid codes from `GET /datasets/invent/domains`.
    """

    rows: Required[int]
    """Number of rows to generate, subject to your plan’s per-launch row cap.

    Treat it as a target: the delivered count can land slightly either side of it,
    so read `row_count` on the finished dataset for what was actually produced.
    """

    translate: Translate
    """
    Translate a sample of the generated rows into further languages, adding one row
    per sampled row and language. Combines with `localize`. Credits are billed on
    the POST-expansion row count, so setting this quotes and charges above `rows`.
    Cannot be combined with `language_expansion`.
    """

    localize: Localize
    """
    Localize a sample of the generated rows to country/language pairs, adding one
    row per sampled row and pair. Combines with `translate`. Credits are billed on
    the POST-expansion row count. Cannot be combined with `language_expansion`.
    """

    language_expansion: Optional[LanguageExpansion]
    """Deprecated: use `translate` and `localize`, which can be combined.

    Optionally translate or localize the generated rows into further languages.
    Credits are billed on the POST-expansion row count, so setting this quotes and
    charges above `rows`. `sample_rate` (0-1) is the share of rows expanded.
    """

    dataset_prompt: str
    """
    Free-text description of the data you want, in your own words — the wizard shows
    this as "Dataset Details". Drives the semantic search that selects rows, so a
    specific prompt yields more relevant data, and it is woven into the generation
    instructions. Written for you from your domain selections when omitted. When
    `domains` and `subdomains` are both omitted this is required, and the domains
    and subdomains are inferred from it; if none can be inferred the request is
    rejected with `400` asking for explicit `domains`/`subdomains` rather than
    generating across every domain.
    """

    prompt: str
    """Deprecated alias for `dataset_prompt`, kept for existing clients.

    Use `dataset_prompt` in new code. `prompt` will be removed in a future release.
    """

    estimate: bool
    """Price the request without creating or charging anything.

    Mirrors `datasets.adapt` — the response carries the same fields either way, with
    the dataset fields null when this is set.
    """

    idempotency_key: str
    """Client-supplied key making retries safe.

    Repeating a request with the same key returns the original dataset instead of
    generating again.
    """


class Translate(TypedDict, total=False):
    """
    Translate a sample of the generated rows into further languages, adding one row per sampled row and language. Combines with `localize`. Credits are billed on the POST-expansion row count, so setting this quotes and charges above `rows`. Cannot be combined with `language_expansion`.
    """

    languages: Required[SequenceNotStr[str]]
    """Target languages, as ISO 639-1 codes.

    Each sampled row gains one translated row per language. Unsupported codes are
    rejected with a sample of the supported ones.
    """

    sample_rate: Required[float]
    """Fraction of rows translated into each language.

    At 0.25 with two languages, 1,000 rows become 1,500.
    """


class LocalizePair(TypedDict, total=False):
    country: Required[str]
    """ISO 3166-1 alpha-2 country code."""

    language: Required[str]
    """Language code, as ISO 639-1 — optionally with a script subtag.

    Supported pairs include codes that are not two letters (`zh-Hant` for Taiwan,
    `yue` for Hong Kong), so the length is not pinned at two here. Membership is
    decided against the supported-pair list, which names an unsupported entry in its
    own 400.
    """


class Localize(TypedDict, total=False):
    """
    Localize a sample of the generated rows to country/language pairs, adding one row per sampled row and pair. Combines with `translate`. Credits are billed on the POST-expansion row count. Cannot be combined with `language_expansion`.
    """

    pairs: Required[Iterable[LocalizePair]]
    """Target country/language pairs.

    Each sampled row gains one row localized to each pair — translated into the
    language and adapted to that country’s conventions. Unsupported combinations are
    rejected.
    """

    sample_rate: Required[float]
    """Fraction of rows localized to each pair.

    At 0.25 with one pair, 1,000 rows become 1,250.
    """


class LanguageExpansionPair(TypedDict, total=False):
    country: Required[str]
    """ISO 3166-1 alpha-2 country code."""

    language: Required[str]
    """Language code, as ISO 639-1 — optionally with a script subtag.

    Supported pairs include codes that are not two letters (`zh-Hant` for Taiwan,
    `yue` for Hong Kong), so the length is not pinned at two here. Membership is
    decided against the supported-pair list, which names an unsupported entry in its
    own 400.
    """


class LanguageExpansion(TypedDict, total=False):
    """Deprecated: use `translate` and `localize`, which can be combined.

    Optionally translate or localize the generated rows into further languages. Credits are billed on the POST-expansion row count, so setting this quotes and charges above `rows`. `sample_rate` (0-1) is the share of rows expanded.
    """

    type: Required[Literal["translate", "localize"]]
    """Expansion mode.

    `translate` produces one new row variant per target language; `localize`
    produces one new row variant per country/language pair.
    """

    languages: SequenceNotStr[str]
    """
    Target language codes (required when type=translate, forbidden when
    type=localize). Mostly ISO 639-1 two-letter codes such as `es`, with
    three-letter codes where no two-letter code exists (`fil`, `yue`) and
    script-tagged codes for Chinese (`zh-Hans`, `zh-Hant`). Matching is
    case-insensitive, and bare `zh` resolves to `zh-Hans`. Validated against the
    supported language list at request time; unknown values return 400 with a sample
    of supported codes.
    """

    pairs: Iterable[LanguageExpansionPair]
    """
    Country/language pairs (required when type=localize, forbidden when
    type=translate). Each pair is validated against the supported country/language
    pair list at request time.
    """

    sample_rate: Required[float]
    """Fraction (0.01–1) of input rows that are expanded per target.

    Output rows ≈ input × (1 + sample_rate × target_count). Required. Credits are
    billed on the expanded output row count.
    """
