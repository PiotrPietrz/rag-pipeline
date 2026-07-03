from azure.storage.blob import BlobServiceClient
from azure.core.credentials import TokenCredential
from pathlib import Path


class AzureBlobUploader:
    def __init__(self, account_url: str, credential: TokenCredential) -> None:
        self.service_client = BlobServiceClient(
            account_url=account_url, credential=credential
        )

    def _ensure_container_exists(self, container: str) -> None:
        container_client = self.service_client.get_container_client(container=container)

        if not container_client.exists():
            container_client.create_container()

    def _upload_blob(
        self, source_file_path: Path, container: str, overwrite: bool = False
    ) -> None:
        blob_name = source_file_path.name
        blob_client = self.service_client.get_blob_client(
            container=container, blob=blob_name
        )

        with open(file=source_file_path, mode="rb") as file:
            blob_client.upload_blob(file, overwrite=overwrite)

    def upload(
        self,
        source_file_paths: Path | list[Path],
        container: str,
        overwrite: bool = False,
    ) -> None:
        self._ensure_container_exists(container=container)

        if isinstance(source_file_paths, list):
            for path in source_file_paths:
                self._upload_blob(
                    source_file_path=path, container=container, overwrite=overwrite
                )
        else:
            self._upload_blob(
                source_file_path=source_file_paths,
                container=container,
                overwrite=overwrite,
            )
