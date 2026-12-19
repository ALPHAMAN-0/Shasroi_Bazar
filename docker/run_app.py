"""Website e app chalai: data database e, dam er model age theke train kora."""

import sys
import threading
from pathlib import Path

import joblib

from database import DatabaseManager
from gui import BazarApp
from online_manager import OnlinePrices

MODEL_FILE = Path.home() / "price_model.joblib"


class TrainedPrices(OnlinePrices):
    """Choto server e train slow, tai model file theke load kore."""

    def __init__(self):
        super().__init__()
        self.saved_model = None
        self.loader = threading.Thread(target=self.load_model, daemon=True)

    def load_model(self) -> None:
        self.saved_model = joblib.load(MODEL_FILE)
        print("The price model is loaded.", flush=True)

    def train_model(self) -> None:
        self.loader.join()
        if self.saved_model is None:        # file na khulle ager moto train
            super().train_model()
        else:
            self.model = self.saved_model


def save_model() -> None:
    """Docker build er shomoy ekbar train kore file e rakhi."""
    online = OnlinePrices()
    online.train_model()
    joblib.dump(online.model, MODEL_FILE)


def main() -> None:
    online = TrainedPrices()
    app = BazarApp(manager=DatabaseManager(), online=online)
    app.update()                  # age window dekhai, pore model load
    print("The app window is open.", flush=True)
    online.loader.start()
    app.mainloop()


if __name__ == "__main__":
    if sys.argv[1:] == ["--train"]:
        save_model()
    else:
        main()
