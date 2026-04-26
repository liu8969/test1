import io
from typing import BinaryIO

from minio import Minio
from minio.error import S3Error

from src.config import settings


class MinioStorage:
    def __init__(self):
        self._client = Minio(
            endpoint=settings.minio_endpoint,
            access_key=settings.minio_access_key,
            secret_key=settings.minio_secret_key,
            secure=settings.minio_secure,
        )
        self._bucket = settings.minio_bucket

    async def ensure_bucket(self):
        if not self._client.bucket_exists(self._bucket):
            self._client.make_bucket(self._bucket)

    async def upload(self, object_name: str, data: bytes, content_type: str = "application/octet-stream"):
        await self.ensure_bucket()
        stream = io.BytesIO(data)
        self._client.put_object(
            bucket_name=self._bucket,
            object_name=object_name,
            data=stream,
            length=len(data),
            content_type=content_type,
        )
        return object_name

    async def download(self, object_name: str) -> bytes:
        try:
            response = self._client.get_object(self._bucket, object_name)
            data = response.read()
            response.close()
            response.release_conn()
            return data
        except S3Error:
            raise FileNotFoundError(f"Object {object_name} not found in bucket {self._bucket}")

    async def delete(self, object_name: str):
        try:
            self._client.remove_object(self._bucket, object_name)
        except S3Error:
            pass

    async def get_url(self, object_name: str) -> str:
        return f"http://{settings.minio_endpoint}/{self._bucket}/{object_name}"
