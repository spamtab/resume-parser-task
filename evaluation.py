import json
from pathlib import Path

PREDICTED_FILE = Path("./extracted_resumes.json")
TRUTH_FILE = Path("./20resumes/resume_truth/resume_truth.json")

with open(PREDICTED_FILE, "r", encoding="utf-8") as f:
    predicted_data = json.load(f)

with open(TRUTH_FILE, "r", encoding="utf-8") as f:
    truth_data = json.load(f)

predicted_dict = {}
for resume in predicted_data:
    predicted_dict[resume["resume_file"]] = resume


truth_dict = {}
for i, resume in enumerate(truth_data, start=1):
    truth_dict[str(i)] = resume

total_resumes = len(truth_dict)

name_correct = 0
email_correct = 0

total_true_skills = 0
total_predicted_skills = 0
total_correct_skills = 0

evaluation_results = []

for resume_file, actual in truth_dict.items():

    predicted = predicted_dict.get(resume_file)

    if predicted is None:
        print(f"Missing prediction: {resume_file}")
        continue

    predicted_name = (predicted.get("name") or "").strip().casefold()
    actual_name = (actual.get("name") or "").strip().casefold()

    name_match = predicted_name == actual_name

    if name_match:
        name_correct += 1

    predicted_email = (predicted.get("email") or "").strip().casefold()
    actual_email = (actual.get("email") or "").strip().casefold()

    email_match = predicted_email == actual_email

    if email_match:
        email_correct += 1

    predicted_skills = {
        skill.strip().casefold()
        for skill in (predicted.get("skills") or [])
        if isinstance(skill, str)
    }

    actual_skills = {
        skill.strip().casefold()
        for skill in (actual.get("skills") or [])
        if isinstance(skill, str)
    }

    correct_skills = predicted_skills.intersection(actual_skills)

    total_predicted_skills += len(predicted_skills)
    total_true_skills += len(actual_skills)
    total_correct_skills += len(correct_skills)

    evaluation_results.append({
        "resume_file": resume_file,
        "name_correct": name_match,
        "email_correct": email_match,
        "correct_skills": sorted(correct_skills),
        "missing_skills": sorted(actual_skills - predicted_skills),
        "extra_skills": sorted(predicted_skills - actual_skills)
    })


name_accuracy = (
    name_correct / total_resumes * 100
    if total_resumes else 0
)

email_accuracy = (
    email_correct / total_resumes * 100
    if total_resumes else 0
)

skills_accuracy = (
    total_correct_skills / total_predicted_skills * 100
    if total_predicted_skills else 0
)

print("\nLLM EVALUATION REPORT")

print(f"\nTotal resumes in ground truth: {total_resumes}")
print(f"Total predictions: {len(predicted_dict)}")

print("\n--- Name Evaluation ---")
print(f"Correct names: {name_correct}/{total_resumes}")
print(f"Name accuracy: {name_accuracy:.2f}%")

print("\n--- Email Evaluation ---")
print(f"Correct emails: {email_correct}/{total_resumes}")
print(f"Email accuracy: {email_accuracy:.2f}%")

print("\n--- Skills Evaluation ---")
print(f"Correct skills: {total_correct_skills}")
print(f"Predicted skills: {total_predicted_skills}")
print(f"Actual skills: {total_true_skills}")

print(f"Skills Accuracy: {skills_accuracy:.2f}%")

with open("evaluation_results.json", "w", encoding="utf-8") as f:
    json.dump(evaluation_results, f, indent=4, ensure_ascii=False)
