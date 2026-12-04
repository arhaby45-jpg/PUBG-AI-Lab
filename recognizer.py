
class GameRecognizer:
    def __init__(self):
        self.objects = []

    def recognize(self, analysis):
        if analysis.get("status") != "analyzed":
            return {
                "status": "error",
                "objects": []
            }

        image = analysis["image"]

        return {
            "status": "ready",
            "screen_size": image.size,
            "objects": self.objects
        }
