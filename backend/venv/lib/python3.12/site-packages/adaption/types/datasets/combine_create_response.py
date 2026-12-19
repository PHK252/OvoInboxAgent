# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["CombineCreateResponse"]


class CombineCreateResponse(BaseModel):
    dataset_id: str
    """The newly created merged Dataset’s ID.

    Returns existing ID on idempotent replay.
    """
