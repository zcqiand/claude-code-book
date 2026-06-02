
import uuid
import shutil
from pathlib import Path

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
MAX_ATTACHMENTS_PER_REPORT = 5

class UploadHandler:
    def __init__(self, storage_root: str = "uploads"):
        self.storage_root = Path(storage_root)
        self.storage_root.mkdir(parents=True, exist_ok=True)

    def upload(self, file_path: str,
               report_id: int,
               original_name: str) -> dict:
        src = Path(file_path)
        ext = src.suffix.lower()
        if ext not in ALLOWED_EXTENSIONS:
            raise ValueError(
                f"不支持的文件类型: {ext}")
        if src.stat().st_size > MAX_FILE_SIZE:
            raise ValueError(
                "文件超过10MB大小限制")

        # 使用UUID重命名防止路径遍历
        stored_name = f"{uuid.uuid4().hex}{ext}"
        report_dir = self.storage_root / str(report_id)
        report_dir.mkdir(exist_ok=True)
        dest = report_dir / stored_name
        shutil.copy2(src, dest)

        return {
            "original_name": original_name,
            "stored_name": stored_name,
            "stored_path": str(dest),
            "file_size": src.stat().st_size,
            "file_type": ext,
        }