from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_ecr_container_image_details import AwsEcrContainerImageDetails, AwsEcrContainerImageDetailsDict


class ResourceDetails(SdkBaseModel):
    aws_ecr_container_image: Optional[AwsEcrContainerImageDetails] = Field(default=UNSET, alias="awsEcrContainerImage")


class ResourceDetailsDict(TypedDict):
    aws_ecr_container_image: NotRequired[AwsEcrContainerImageDetailsDict]
