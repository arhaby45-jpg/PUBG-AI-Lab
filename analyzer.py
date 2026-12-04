
from PIL import Image
from io import BytesIO


class GameAnalyzer:
    def analyze_screen(self, image_data):
        try:
            image = Image.open(BytesIO(image_data)).convert("RGB")

            width, height = image.size

            return {
                "screen_width": width,
                "screen_height": height,
                "image": image,
                "status": "analyzed"
            }

        except Exception as error:
            return {
                "status": "error",
                "message": str(error)
            }
