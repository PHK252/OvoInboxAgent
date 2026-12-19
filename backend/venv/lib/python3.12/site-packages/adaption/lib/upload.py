from __future__ import annotations

import os
import time
import asyncio
import hashlib
import contextlib
from typing import TYPE_CHECKING, Iterator, AsyncIterator
from pathlib import Path
from typing_extensions import Literal

import httpx

if TYPE_CHECKING:
    from adaption.resources.datasets.upload import UploadResource, AsyncUploadResource
    from adaption.resources.datasets.datasets import DatasetsResource, AsyncDatasetsResource

from adaption.types.dataset_create_params import Source, SourceColumnMapping
from adaption.types.datasets.upload_complete_by_id_response import UploadCompleteByIDResponse

FileFormat = Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"]

# Mirrors Source.processing_mode, which codegen emits inline in
# the TypedDict rather than as an importable alias. Drift is caught by pyright
# on the assignment in build_file_source, not silently — that is how the
# adapt/raw rename surfaced here.
ProcessingMode = Literal["adapt", "raw"]

SUPPORTED_FORMATS: dict[str, FileFormat] = {
    ".csv": "csv",
    ".json": "json",
    ".jsonl": "jsonl",
    ".parquet": "parquet",
    ".pdf": "pdf",
    ".docx": "docx",
    ".pptx": "pptx",
    ".xlsx": "xlsx",
    ".html": "html",
    ".zip": "zip",
    ".txt": "txt",
}

TABULAR_FORMATS: frozenset[FileFormat] = frozenset({"csv", "json", "jsonl", "parquet"})

S3_PUT_TIMEOUT = httpx.Timeout(120.0, connect=15.0)
S3_PUT_ATTEMPTS = 3
S3_PUT_BACKOFF = 1.0
# A body sent as one bytes buffer is a single write, so over TLS the write
# timeout capped the whole upload. Streaming it in chunks makes the timeout a
# per-chunk stall limit, so a slow but live upload of any size completes.
S3_PUT_CHUNK_SIZE = 1024 * 1024


def _iter_chunks(content: bytes) -> Iterator[bytes]:
    view = memoryview(content)
    for start in range(0, len(view), S3_PUT_CHUNK_SIZE):
        yield bytes(view[start : start + S3_PUT_CHUNK_SIZE])


async def _aiter_chunks(content: bytes) -> AsyncIterator[bytes]:
    for chunk in _iter_chunks(content):
        yield chunk


def _put_headers(content: bytes) -> dict[str, str]:
    # An explicit length stops httpx from falling back to chunked transfer
    # encoding, which S3 presigned PUTs reject.
    return {"Content-Length": str(len(content))}


def _is_retryable_put_error(error: Exception) -> bool:
    if isinstance(error, httpx.HTTPStatusError):
        return error.response.status_code >= 500
    return isinstance(error, httpx.TransportError)


def put_to_s3(url: str, content: bytes) -> None:
    """PUT to a presigned URL, retrying transport errors and 5xx."""
    for attempt in range(1, S3_PUT_ATTEMPTS + 1):
        try:
            httpx.put(
                url, content=_iter_chunks(content), headers=_put_headers(content), timeout=S3_PUT_TIMEOUT
            ).raise_for_status()
            return
        except (httpx.TransportError, httpx.HTTPStatusError) as e:
            if attempt == S3_PUT_ATTEMPTS or not _is_retryable_put_error(e):
                raise
            time.sleep(S3_PUT_BACKOFF * 2 ** (attempt - 1))


async def async_put_to_s3(url: str, content: bytes) -> None:
    """Async version of put_to_s3."""
    async with httpx.AsyncClient(timeout=S3_PUT_TIMEOUT) as http:
        for attempt in range(1, S3_PUT_ATTEMPTS + 1):
            try:
                (await http.put(url, content=_aiter_chunks(content), headers=_put_headers(content))).raise_for_status()
                return
            except (httpx.TransportError, httpx.HTTPStatusError) as e:
                if attempt == S3_PUT_ATTEMPTS or not _is_retryable_put_error(e):
                    raise
                await asyncio.sleep(S3_PUT_BACKOFF * 2 ** (attempt - 1))


def build_file_source(
    file_format: FileFormat,
    dataset_name: str,
    processing_mode: ProcessingMode | None,
    column_mapping: SourceColumnMapping | None,
) -> Source:
    """Assemble the file source, omitting optional keys the caller left unset."""
    if processing_mode == "raw" and file_format not in TABULAR_FORMATS:
        raise ValueError(
            f"processing_mode 'raw' needs a tabular file (csv, json, jsonl, or parquet); got '{file_format}'"
        )
    if processing_mode == "raw" and column_mapping is None:
        raise ValueError("column_mapping is required when processing_mode is 'raw'")

    source = Source(file_format=file_format, name=dataset_name)
    if processing_mode is not None:
        source["processing_mode"] = processing_mode
    if column_mapping is not None:
        source["column_mapping"] = column_mapping
    return source


def do_upload_file(
    datasets: DatasetsResource,
    upload: UploadResource,
    path: str | os.PathLike[str],
    *,
    name: str | None = None,
    processing_mode: ProcessingMode | None = None,
    column_mapping: SourceColumnMapping | None = None,
) -> UploadCompleteByIDResponse:
    """Validate file, create dataset, PUT to S3, complete upload."""
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File does not exist: {file_path}")
    if not file_path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    ext = file_path.suffix.lower()
    file_format = SUPPORTED_FORMATS.get(ext)
    if file_format is None:
        raise ValueError(f"Unsupported file format '{ext}'. Supported: {', '.join(SUPPORTED_FORMATS)}")

    dataset_name = name or file_path.stem
    file_size = file_path.stat().st_size

    create_resp = datasets.create(source=build_file_source(file_format, dataset_name, processing_mode, column_mapping))

    if create_resp.upload_instructions is None:
        raise RuntimeError("Server did not return upload instructions for file source")

    with open(file_path, "rb") as f:
        file_bytes = f.read()

    try:
        put_to_s3(create_resp.upload_instructions.url, file_bytes)
    except BaseException:
        # The dataset would otherwise sit in `pending` forever, holding no file.
        # BaseException so a Ctrl-C mid-PUT cleans up too.
        with contextlib.suppress(Exception):
            datasets.delete(create_resp.dataset_id)
        raise

    sha256 = hashlib.sha256(file_bytes).hexdigest()
    return upload.complete_by_id(
        create_resp.dataset_id,
        file_size_bytes=file_size,
        sha256=sha256,
    )


async def async_do_upload_file(
    datasets: AsyncDatasetsResource,
    upload: AsyncUploadResource,
    path: str | os.PathLike[str],
    *,
    name: str | None = None,
    processing_mode: ProcessingMode | None = None,
    column_mapping: SourceColumnMapping | None = None,
) -> UploadCompleteByIDResponse:
    """Async version of do_upload_file."""
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File does not exist: {file_path}")
    if not file_path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    ext = file_path.suffix.lower()
    file_format = SUPPORTED_FORMATS.get(ext)
    if file_format is None:
        raise ValueError(f"Unsupported file format '{ext}'. Supported: {', '.join(SUPPORTED_FORMATS)}")

    dataset_name = name or file_path.stem
    file_size = file_path.stat().st_size

    create_resp = await datasets.create(
        source=build_file_source(file_format, dataset_name, processing_mode, column_mapping)
    )

    if create_resp.upload_instructions is None:
        raise RuntimeError("Server did not return upload instructions for file source")

    with open(file_path, "rb") as f:
        file_bytes = f.read()

    try:
        await async_put_to_s3(create_resp.upload_instructions.url, file_bytes)
    except BaseException:
        # Also runs on cancellation; shield the delete so a second cancel can't abandon it.
        with contextlib.suppress(Exception):
            await asyncio.shield(datasets.delete(create_resp.dataset_id))
        raise

    sha256 = hashlib.sha256(file_bytes).hexdigest()
    return await upload.complete_by_id(
        create_resp.dataset_id,
        file_size_bytes=file_size,
        sha256=sha256,
    )
