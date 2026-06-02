
from abc import ABC, abstractmethod

class StorageBackend(ABC):
    @abstractmethod
    def save(self, file_path: str,
             report_id: int) -> str:
        """保存文件，返回存储路径/URL"""
        pass

    @abstractmethod
    def get_url(self, stored_path: str,
                expires: int = 3600) -> str:
        """获取文件访问URL"""
        pass

class LocalStorage(StorageBackend):
    def __init__(self, root: str = "uploads"):
        self.root = Path(root)

    def save(self, file_path: str,
             report_id: int) -> str:
        dest_dir = self.root / str(report_id)
        dest_dir.mkdir(parents=True, exist_ok=True)
        name = f"{uuid.uuid4().hex}{Path(file_path).suffix}"
        dest = dest_dir / name
        shutil.copy2(file_path, dest)
        return str(dest)

    def get_url(self, stored_path: str,
                expires: int = 3600) -> str:
        return f"file://{stored_path}"

class S3Storage(StorageBackend):
    def __init__(self, bucket: str, prefix: str):
        self.bucket = bucket
        self.prefix = prefix

    def save(self, file_path: str,
             report_id: int) -> str:
        key = f"{self.prefix}/{report_id}/{uuid.uuid4().hex}"
        # boto3.client('s3').upload_file(...)
        return f"s3://{self.bucket}/{key}"

    def get_url(self, stored_path: str,
                expires: int = 3600) -> str:
        # 生成预签名URL
        return f"{stored_path}?presigned=true"