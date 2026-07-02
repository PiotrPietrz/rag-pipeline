from azure.storage.blob import BlobServiceClient
from azure.core.credentials import TokenCredential
from pathlib import Path


class AzureBlobUploader:
    def __init__(self, account_url: str, credential: TokenCredential) -> None:
        self.service_client = BlobServiceClient(
            account_url=account_url, credential=credential
        )

    def upload_blob(
        self, source_file_path: Path, container: str, overwrite: bool = False
    ) -> None:
        blob_name = source_file_path.name
        blob_client = self.service_client.get_blob_client(
            container=container, blob=blob_name
        )

        with open(file=source_file_path, mode="rb") as file:
            blob_client.upload_blob(file, overwrite=overwrite)

    def upload_blobs(
        self, source_file_paths: list[Path], container: str, overwrite: bool = False
    ) -> None:
        for path in source_file_paths:
            self.upload_blob(
                source_file_path=path, container=container, overwrite=overwrite
            )
