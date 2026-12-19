# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel

__all__ = ["DatasetInventDomainsResponse", "Domain", "DomainSubdomain"]


class DomainSubdomain(BaseModel):
    code: str
    """
    Qualified code to send in `subdomains` — copy it as-is rather than assembling
    it.
    """

    title: str
    """Human-readable name."""


class Domain(BaseModel):
    code: str
    """Code to send in `domains`."""

    title: str
    """Human-readable name."""

    subdomains: List[DomainSubdomain]
    """Subdomains available within this domain.

    Empty when the domain has no subdivision — send the domain code alone.
    """


class DatasetInventDomainsResponse(BaseModel):
    domains: List[Domain]
