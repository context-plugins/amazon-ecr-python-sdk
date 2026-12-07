from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.image_status_image_detail import ImageStatusImageDetailOrStr
from .image_scan_findings_summary import ImageScanFindingsSummary, ImageScanFindingsSummaryDict
from .image_scan_status import ImageScanStatus, ImageScanStatusDict


class ImageDetail(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry to which this image belongs."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository to which this image belongs."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The sha256 digest of the image manifest."""

    image_tags: Optional[list[str]] = Field(default=UNSET, alias="imageTags")
    """The list of tags associated with this image."""

    image_size_in_bytes: Optional[int] = Field(default=UNSET, alias="imageSizeInBytes")
    """The size, in bytes, of the image in the repository. If the image is a manifest list, this will be the max size of
    all manifests in the list. Starting with Docker version 1.9, the Docker client compresses image layers before
    pushing them to a V2 Docker registry. The output of the docker images command shows the uncompressed image size.
    Therefore, Docker might return a larger image than the image shown in the Amazon Web Services Management Console."""

    image_pushed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="imagePushedAt")
    """The date and time, expressed in standard JavaScript date format, at which the current image was pushed to the
    repository."""

    image_scan_status: Optional[ImageScanStatus] = Field(default=UNSET, alias="imageScanStatus")
    image_scan_findings_summary: Optional[ImageScanFindingsSummary] = Field(
        default=UNSET, alias="imageScanFindingsSummary"
    )
    image_manifest_media_type: Optional[str] = Field(default=UNSET, alias="imageManifestMediaType")
    """The media type of the image manifest."""

    artifact_media_type: Optional[str] = Field(default=UNSET, alias="artifactMediaType")
    """The artifact media type of the image."""

    last_recorded_pull_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRecordedPullTime")
    """The date and time, expressed in standard JavaScript date format, when Amazon ECR recorded the last image pull.
    Amazon ECR refreshes the last image pull timestamp at least once every 24 hours. For example, if you pull an image
    once a day then the lastRecordedPullTime timestamp will indicate the exact time that the image was last pulled.
    However, if you pull an image once an hour, because Amazon ECR refreshes the lastRecordedPullTime timestamp at least
    once every 24 hours, the result may not be the exact time that the image was last pulled."""

    subject_manifest_digest: Optional[str] = Field(default=UNSET, alias="subjectManifestDigest")
    """The digest of the subject manifest for images that are referrers."""

    image_status: Optional[ImageStatusImageDetailOrStr] = Field(default=UNSET, alias="imageStatus")
    """The current status of the image."""

    last_archived_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastArchivedAt")
    """The date and time, expressed in standard JavaScript date format, when the image was last transitioned to Amazon
    ECR archive."""

    last_activated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastActivatedAt")
    """The date and time, expressed in standard JavaScript date format, when the image was last restored from Amazon ECR
    archive to Amazon ECR standard."""


class ImageDetailDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    image_digest: NotRequired[str]
    image_tags: NotRequired[list[str]]
    image_size_in_bytes: NotRequired[int]
    image_pushed_at: NotRequired[RFC3339DateTime]
    image_scan_status: NotRequired[ImageScanStatusDict]
    image_scan_findings_summary: NotRequired[ImageScanFindingsSummaryDict]
    image_manifest_media_type: NotRequired[str]
    artifact_media_type: NotRequired[str]
    last_recorded_pull_time: NotRequired[RFC3339DateTime]
    subject_manifest_digest: NotRequired[str]
    image_status: NotRequired[ImageStatusImageDetailOrStr]
    last_archived_at: NotRequired[RFC3339DateTime]
    last_activated_at: NotRequired[RFC3339DateTime]
