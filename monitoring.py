import json
import os
from datetime import datetime, timezone

LOG_FILE = "logs/predictions.jsonl"

def log_prediction(input_data, prediction, model_name):
    os.makedirs("logs", exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "model": model_name,
        "prediction": prediction,
        "input": input_data
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

    return record
