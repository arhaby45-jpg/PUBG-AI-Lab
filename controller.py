
import subprocess
import time


class GameController:
    def __init__(self, device=None):
        self.device = device

    def _run(self, command):
        args = ["adb"]

        if self.device:
            args += ["-s", self.device]

        args += ["shell"] + command

        try:
            result = subprocess.run(
                args,
                capture_output=True,
                text=True,
                timeout=10
            )

            if result.returncode != 0:
                print("ADB error:", result.stderr.strip())
                return False

            return True

        except Exception as error:
            print("Controller error:", error)
            return False

    def tap(self, x, y):
        return self._run([
            "input", "tap", str(x), str(y)
        ])

    def swipe(self, x1, y1, x2, y2, duration=300):
        return self._run([
            "input", "swipe",
            str(x1), str(y1),
            str(x2), str(y2),
            str(duration)
        ])

    def press(self, key):
        return self._run([
            "input", "keyevent", str(key)
        ])


if __name__ == "__main__":
    controller = GameController()
    print("PUBG AI Lab Controller ready")
