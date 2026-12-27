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
results = []

for resume_file in resume_files:

    resume_text = resume_file.read_text(encoding="utf-8")

    prompt = f"""
    Extract the name, email, total years of experience, and skills from this resume.
    Return only valid JSON in this format:

    {{
        "name": "Full name",
        "email": "email address",
        "total_years_experience": (calculated total years of experience as a number),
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

    result = response.json()

    raw_output = result["choices"][0]["message"]["content"]

    raw_output = raw_output.strip()

    if raw_output.startswith("```"):
        raw_output = raw_output.split("\n", 1)[1]

    if raw_output.endswith("```"):
        raw_output = raw_output[:-3]

    raw_output = raw_output.strip()

    try:
        predicted = json.loads(raw_output)
        
        predicted["resume_file"] = resume_file.name

        results.append(predicted)

        print(f"Processed: {resume_file.name}")

    except json.JSONDecodeError as e:
        print(f"Invalid JSON in resume: {resume_file.name}")
        print("Error:", e)

    output_file = Path("extracted_resumes.json")
    output_file.write_text(
        json.dumps(results, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    continue