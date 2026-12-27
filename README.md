# Local LLM Resume Parser

A small Python project that uses a locally served Qwen model through
llama.cpp's OpenAI-compatible API to extract resume details, then compares
those predictions with labeled ground truth.

## What it extracts

- Name
- Email
- Total years of experience
- Skills

## Requirements

- Python 3
- [llama.cpp](https://github.com/ggml-org/llama.cpp) with the `llama` CLI
- The Qwen model used below (downloaded by llama.cpp on first use, if needed)

Install the Python dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Run

Start the local model server in one terminal:

```bash
llama serve -hf Qwen/Qwen2.5-1.5B-Instruct-GGUF:Q4_K_M
```

The parser expects the server at `http://localhost:9931/v1/chat/completions`.
With the server running, parse the resumes from the project root:

```bash
python3 main.py
```

This reads resume text files from `20resumes/resumetxt/` and writes model
predictions to `extracted_resumes.json`.

In another terminal, evaluate the predictions against
`20resumes/resume_truth/resume_truth.json`:

```bash
python3 evaluation.py
```

The evaluator prints summary metrics and writes per-resume comparisons to
`evaluation_results.json`. Stop the local model server with:

```bash
llama service stop
```

## Evaluation results

Current recorded results, across 21 resumes:

| Metric | Result |
| --- | ---: |
| Name accuracy | 21/21 (100.00%) |
| Email accuracy | 20/21 (95.24%) |
| Skills matched | 90 |
| Skills predicted | 94 |
| Skills in ground truth | 112 |
| Skills accuracy | 90/94 (95.74%) |

Name and email accuracy require an exact match after trimming whitespace and
ignoring letter case. Skills accuracy is the number of matched skills divided
by the number of predicted skills; skill strings are compared case-insensitively
after trimming whitespace.