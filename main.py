
from analyzer import GameAnalyzer
from recognizer import GameRecognizer
from controller import GameController


class PUBGAILab:
    def __init__(self):
        self.analyzer = GameAnalyzer()
        self.recognizer = GameRecognizer()
        self.controller = GameController()

    def analyze_frame(self, image_data):
        analysis = self.analyzer.analyze_screen(image_data)

        if analysis["status"] != "analyzed":
            return analysis

        return self.recognizer.recognize(analysis)


if __name__ == "__main__":
    bot = PUBGAILab()
    print("PUBG AI Lab systems connected")
