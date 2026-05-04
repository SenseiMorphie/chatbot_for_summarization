import os
from huggingface_hub import InferenceClient

HF_MODEL_ID = os.getenv("HF_MODEL_ID", "facebook/bart-large-cnn")

def summarize_text(text: str) -> str:
    client = InferenceClient(
        token=os.getenv("HUGGINGFACEHUB_API_TOKEN")
    )

    result = client.summarization(
        text
    )

    return result["summary_text"]
    result = client.summarization(
    text,
    temperature=1.7
)