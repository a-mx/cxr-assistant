from io import BytesIO
from PIL import Image
from src.inference.generator import Generator
from src.inference.config import MODEL_PATH, PROMPT_PATH, MAX_NEW_TOKENS


class InferenceService:
    def __init__(self):
        self.generator = Generator(MODEL_PATH, PROMPT_PATH)

    @staticmethod
    def _open_image(data: bytes):
        with Image.open(BytesIO(data)) as image:
            image.load()
            return image.convert("RGB")

    def generate(self, frontal: bytes, lateral: bytes | None, context: str):
        return self.generator.generate(
            self._open_image(frontal),
            lateral_image=self._open_image(lateral) if lateral else None,
            retrieved_context=context,
            max_new_tokens=MAX_NEW_TOKENS,
        )