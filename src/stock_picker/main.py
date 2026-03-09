#!/usr/bin/env python
import warnings
import os
from datetime import datetime
from stock_picker.crew import StockPicker

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")
os.makedirs("output", exist_ok=True)


def run():
    inputs = {
        "sector": "Technology",
        "current_date": str(datetime.now()),
    }
    result = StockPicker().crew().kickoff(inputs=inputs)
    print("\n\n=== FINAL DECISION ===\n\n")
    print(result.raw)


if __name__ == "__main__":
    run()
