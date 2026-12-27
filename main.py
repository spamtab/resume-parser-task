import httpx
import json
from pathlib import Path

MODEL_PATH="/home/sjduser/myfolder/huggingface models/hub/models--Qwen--Qwen2.5-1.5B-Instruct-GGUF/snapshots/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf"

LLAMA_URL = "http://localhost:9931/v1/chat/completions"

RESUMES_DIR = Path("./20resumes/resumetxt")
resume_files = sorted(
    RESUMES_DIR.glob("*.txt"),
    key=lambda file: int(file.stem)
)

for resume_file in resume_files:

    resume_text = resume_file.read_text(encoding="utf-8")

    prompt = f"""
    Extract the name, email, and skills from this resume and return them as a JSON file.
    Resume:
    {resume_text}
    """

    response = httpx.post(
    LLAMA_URL,
    json={
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0
    },
    timeout=180
    )

    result = response.json()
    raw_output = result["choices"][0]["message"]["content"]

    predicted = json.loads(raw_output)

    print(predicted)