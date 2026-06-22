"""ZIP file extraction logic"""
import os, zipfile, uuid
from app.core.config import settings
from app.utils.logger import logger


class ZipExtractor:

    @staticmethod
    def extract(zip_path: str) -> str:
        """Extract a ZIP archive and return the extraction directory."""
        dest = os.path.join(settings.UPLOAD_DIR, "extracted", uuid.uuid4().hex)
        os.makedirs(dest, exist_ok=True)

        if not zipfile.is_zipfile(zip_path):
            raise ValueError(f"File is not a valid ZIP: {zip_path}")

        with zipfile.ZipFile(zip_path, "r") as zf:
            # Security: prevent path traversal
            for member in zf.namelist():
                member_path = os.path.realpath(os.path.join(dest, member))
                if not member_path.startswith(os.path.realpath(dest)):
                    raise ValueError("Unsafe ZIP path detected (path traversal attempt)")
            zf.extractall(dest)

        logger.info(f"ZIP extracted to: {dest}")
        return dest
