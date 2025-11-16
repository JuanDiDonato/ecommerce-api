import os
import time
from pathlib import Path

import aiofiles
from fastapi import UploadFile

STATIC_FILES_PATH: Path = Path(__file__).resolve().parent.parent.parent / "static"

class FilesService:

    async def write(self, file: UploadFile) -> str:
        file_extension: str = file.content_type.split("/")[-1]
        filename: str = self._get_filename(file_extension)
        async with aiofiles.open(f"{STATIC_FILES_PATH}/{filename}", 'wb') as out_file:
            while content := await file.read(65536):
                await out_file.write(content)

        await file.close()
        return f"http://localhost:8000/images/{filename}"

    async def write_bytes(self, file_bytes: bytes):
        async with aiofiles.open(f"{STATIC_FILES_PATH}/{self._get_filename()}", "wb") as out:
            await out.write(file_bytes)
            await out.flush()

    def delete(self, filename: str):
        try:
            os.remove(f"{STATIC_FILES_PATH}/{filename}")
        except Exception as e:
            print(f"Fail to delete file: {e}")

    @staticmethod
    def _get_filename(extension: str = "jpg") -> str:
        return f"image_{int(round(time.time() * 1000))}.{extension}"