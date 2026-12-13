import argparse
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "logs" / "audit.jsonl"
MODEL_CARD = "./docs/model_card.md"


def find_entry(request_id: str):
    if not LOG_FILE.exists():
        return None
    with open(LOG_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            if entry.get("request_id") == request_id:
                return entry
    return None


def main():
    parser = argparse.ArgumentParser(description="Reconstitue l'historique d'une prédiction")
    parser.add_argument("--request_id", required=True)
    args = parser.parse_args()

    entry = find_entry(args.request_id)
    if entry is None:
        print(f"Aucun log trouvé pour le request_id : {args.request_id}")
        sys.exit(1)

    print()
    print(f"Request ID      : {entry.get('request_id')}")
    print(f"Timestamp       : {entry.get('timestamp')}")
    print(f"Prediction      : {entry.get('prediction')}")
    print(f"Confidence      : {entry.get('confidence')}")
    print(f"Latency (ms)    : {entry.get('latency_ms')}")
    print(f"Input hash      : {entry.get('input_hash')}")
    print()
    print("--- Model Metadata ---")
    print()
    print(f"Model Version   : {entry.get('model_version')}")
    print(f"MLflow Run ID   : {entry.get('mlflow_run_id')}")
    print(f"Git SHA         : {entry.get('git_sha')}")
    print()
    print("--- User ---")
    print()
    print(f"User Pseudonym  : {entry.get('user_id_pseudo')}")
    print()
    print("--- Documentation ---")
    print()
    print(f"Model Card      : {MODEL_CARD}")
    print()


if __name__ == "__main__":
    main()
