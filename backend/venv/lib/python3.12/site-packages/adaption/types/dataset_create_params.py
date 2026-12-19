# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["DatasetCreateParams", "Source", "SourceColumnMapping"]


class DatasetCreateParams(TypedDict, total=False):
    source: Required[Source]
    """Dataset source.

    Pass `url` to import from HuggingFace, Kaggle, Google Sheets, or a public S3 or
    Cloud Storage object (.csv, .json, .jsonl, or .parquet), or `name` +
    `file_format` to upload a file. For Sheets, optional `sheet_names` selects tabs
    (omit or `[]` for all).
    """


class SourceColumnMapping(TypedDict, total=False):
    """
    Required when processing_mode is `raw`: which columns to canonicalize as the prompt and the answer — either a completion, or a chosen / rejected pair. Ignored when the dataset is adapted.
    """

    prompt: Required[str]
    """Name of the raw column holding the prompt / input text"""

    completion: str
    """Name of the raw column holding the completion / target text.

    Required unless chosen and rejected are given.
    """

    chosen: str
    """Name of the raw column holding the preferred response.

    Give it together with rejected to ingest a preference dataset.
    """

    rejected: str
    """Name of the raw column holding the dispreferred response.

    Give it together with chosen.
    """

    reasoning_trace: str
    """Name of the raw column holding a reasoning trace.

    It is stored as `original_reasoning_trace`, kept apart from the
    `reasoning_trace` an adaptation generates; name that column as
    `column_mapping.reasoning_trace` when you launch training to train on it.
    """

    context: SequenceNotStr[str]
    """Names of raw columns to fold in as context alongside the prompt.

    Each is validated against the uploaded file at ingestion; an unknown name fails
    the request listing the available columns. The columns themselves are kept in
    the dataset as well as folded.
    """


class Source(TypedDict, total=False):
    """Dataset source.

    Pass `url` to import from HuggingFace, Kaggle, Google Sheets, or a public S3 or Cloud Storage object (.csv, .json, .jsonl, or .parquet), or `name` + `file_format` to upload a file. For Sheets, optional `sheet_names` selects tabs (omit or `[]` for all).
    """

    url: str
    """HuggingFace, Kaggle, Google Sheets, or public S3 or Cloud Storage object URL.

    Provide it to import from that source; omit it to upload a local file instead.
    An object URL is one https file ending in .csv, .json, .jsonl, or .parquet.
    """

    files: SequenceNotStr[str]
    """File paths to download from the source.

    Required with HuggingFace/Kaggle `url`. Not used for Google Sheets — use
    `sheet_names` (or `sheet_name`) instead — or for a public S3 or Cloud Storage
    object URL.
    """

    sheet_names: SequenceNotStr[str]
    """Google Sheets tab titles to import.

    Only for Google Sheets `url`. Omit or pass `[]` to import every tab; pass one or
    more titles to import only those tabs.
    """

    sheet_name: str
    """Legacy single Google Sheets tab title.

    Ignored when `sheet_names` is present (including `[]`).
    """

    access: Literal["oauth", "public"]
    """Google Sheets only.

    `public` imports a link-shared spreadsheet without a connected Google account.
    `oauth` (default) uses the connected account and may be unavailable on some
    accounts.
    """

    name: str
    """Name for the dataset.

    Required for file uploads, where it may double as a filename ("sales-data.csv")
    to supply the format; derived from the URL for provider imports.
    """

    file_format: Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"]
    """Format of the file being uploaded.

    Optional when `name` ends in a supported extension — it is inferred from there,
    and an explicit value overrides it.
    """

    processing_mode: Literal["adapt", "raw"]
    """How the data is ingested, for both uploads and provider imports.

    `adapt` (default) runs it through the adaptation pipeline. `raw` materializes
    the data straight to a trainable dataset with no augmentation, and needs a
    column_mapping plus tabular input — `file_format` for an upload, or `files` for
    an import. Imported files are read as one dataset, so they must share a single
    format and schema. Either can then be fine-tuned or run through AutoScientist.
    """

    column_mapping: SourceColumnMapping
    """
    Required when processing_mode is `raw`: which columns to canonicalize as the
    prompt and the answer — either a completion, or a chosen / rejected pair.
    Ignored when the dataset is adapted.
    """
