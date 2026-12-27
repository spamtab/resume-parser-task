import httpx
import json
from pathlib import Path

MODEL_PATH="/home/sjduser/myfolder/huggingface models/hub/models--Qwen--Qwen2.5-1.5B-Instruct-GGUF/snapshots/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf"
MODEL_NAME = "Qwen/Qwen2.5-1.5B-Instruct-GGUF:Q4_K_M"

LLAMA_URL = "http://localhost:9931/v1/chat/completions"

RESUMES_DIR = Path("./20resumes/resumetxt")
resume_files = sorted(
    [f for f in RESUMES_DIR.iterdir() if f.is_file()],
    key=lambda file: int(file.name)
)

for resume_file in resume_files:

    resume_text = resume_file.read_text(encoding="utf-8")

    prompt = f"""
    Extract the name, email, and skills from this resume.
    Return only valid JSON in this format:

    {{
        "name": "Full name",
        "email": "email address",
        "skills": ["skill1", "skill2"]
    }}

    Do not invent missing information.

    Resume:
    {resume_text}
    """

    response = httpx.post(
        LLAMA_URL,
        json={
            "model": MODEL_NAME,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0
        },
        timeout=180
    )

    # result = response.json()
    # raw_output = result["choices"][0]["message"]["content"]

    # print("Raw LLM response:", raw_output, flush=True)

    print("HTTP status:", response.status_code)
    print("Full server response:", response.text)

    result = response.json()

    if "choices" not in result:
        print("The server did not return a completion.")
        print("Response details:", result)
        exit()

    raw_output = result["choices"][0]["message"]["content"]

    print("Raw LLM response:", raw_output)

    break

    # predicted = json.loads(raw_output)