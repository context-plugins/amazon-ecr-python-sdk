from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AwsEcrContainerImageDetails(SdkBaseModel):
    architecture: Optional[str] = UNSET
    """The architecture of the Amazon ECR container image."""

    author: Optional[str] = UNSET
    """The image author of the Amazon ECR container image."""

    image_hash: Optional[str] = Field(default=UNSET, alias="imageHash")
    """The image hash of the Amazon ECR container image."""

    image_tags: Optional[list[str]] = Field(default=UNSET, alias="imageTags")
    """The image tags attached to the Amazon ECR container image."""

    platform: Optional[str] = UNSET
    """The platform of the Amazon ECR container image."""

    pushed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="pushedAt")
    """The date and time the Amazon ECR container image was pushed."""

    last_in_use_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastInUseAt")
    """The most recent date and time a cluster was running the image."""

    in_use_count: Optional[int] = Field(default=UNSET, alias="inUseCount")
    """The number of Amazon ECS or Amazon EKS clusters currently running the image."""

    registry: Optional[str] = UNSET
    """The registry the Amazon ECR container image belongs to."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository the Amazon ECR container image resides in."""


class AwsEcrContainerImageDetailsDict(TypedDict):
    architecture: NotRequired[str]
    author: NotRequired[str]
    image_hash: NotRequired[str]
    image_tags: NotRequired[list[str]]
    platform: NotRequired[str]
    pushed_at: NotRequired[RFC3339DateTime]
    last_in_use_at: NotRequired[RFC3339DateTime]
    in_use_count: NotRequired[int]
    registry: NotRequired[str]
    repository_name: NotRequired[str]
