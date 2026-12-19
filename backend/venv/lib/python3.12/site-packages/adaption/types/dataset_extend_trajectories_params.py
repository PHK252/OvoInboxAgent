# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["DatasetExtendTrajectoriesParams", "ColumnMapping", "JobSpecification"]


class DatasetExtendTrajectoriesParams(TypedDict, total=False):
    column_mapping: ColumnMapping
    """Column role assignments.

    Required for real runs, optional for estimate-only requests.
    """

    job_specification: JobSpecification
    """Job execution parameters"""

    estimate: bool
    """
    When true, validates the request and returns the estimated credit cost without
    starting a run.
    """


class ColumnMapping(TypedDict, total=False):
    """Column role assignments.

    Required for real runs, optional for estimate-only requests.
    """

    chat: str
    """
    Column holding each row's conversation as a list of `{"role", "content"}` turns
    (or a JSON string encoding that list), ending on the assistant's reply. The full
    conversation is the trajectory the next user message is generated from. Send
    `chat` alone, or `prompt` with `completion` instead. Not available on an adapted
    dataset: adapt splits the chat column into `original_prompt` and
    `original_completion`, so map those with `prompt` and `completion`.
    """

    prompt: str
    """
    Column holding the conversation up to and including the user's last turn: a list
    of `{"role", "content"}` turns (or a JSON string encoding that list), or a plain
    string read as a single user turn. Requires `completion`; not allowed with
    `chat`. On an adapted dataset, a column of its download: `original_prompt` if it
    was adapted from a chat column, otherwise the dataset's own prompt column.
    """

    completion: str
    """Column holding the assistant's final reply to `prompt`, as plain text.

    It becomes the last turn of the trajectory. Requires `prompt`; not allowed with
    `chat`. On an adapted dataset, a column of its download: `enhanced_completion`
    extends the adapted reply, the original completion column extends the reply as
    uploaded.
    """


class JobSpecification(TypedDict, total=False):
    """Job execution parameters"""

    max_rows: float
    """Maximum number of rows to process in this run"""

    idempotency_key: str
    """Client-generated idempotency key for safe retries.

    If a launch with the same key already exists, the original response is returned.
    """
