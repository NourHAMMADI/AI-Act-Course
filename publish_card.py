import os
from huggingface_hub import HfApi, ModelCard

REPO_ID = "MonVraiUsername/ch02-iris"

token = os.getenv("HF_TOKEN")
if token is None:
    raise ValueError("HF_TOKEN manquant")

api = HfApi(token=token)
api.create_repo(repo_id=REPO_ID, repo_type="model", private=True, exist_ok=True)

card = ModelCard.load("model_card.md")
card.push_to_hub(REPO_ID, token=token)

print("Model Card publiée avec succès.")
