
import csv

from database import questions
from evaluator import evaluate_answer, generate_ai_feedback


print("===== AI SHORT ANSWER GRADER =====")

name = input("Enter student name: ")
roll = input("Enter roll number: ")

total = 0
results = []

for qid, details in questions.items():

    print("\nQuestion:", details["question"])

    answer = input("Enter your answer: ")

    if not answer.strip():
        print("Empty answer. Skipping evaluation.")
        continue

    result = evaluate_answer(answer, details)

    marks = result["marks"]
    total += marks

    print("\nMarks:", marks, "/ 10")
    print("Correct concepts:", result["correct"])
    print("Missing concepts:", result["missing"])
    print("Mistakes:", result["mistakes"])

    print("\nGenerating AI Feedback...")

    try:
        feedback = generate_ai_feedback(
            details["question"],
            answer,
            result
        )

    except Exception as e:
        feedback = "AI feedback unavailable. Check Ollama."
        print("Ollama Error:", e)

    print("\nGenAI Feedback:", feedback)

    results.append([
        name,
        roll,
        details["question"],
        answer,
        marks,
        ", ".join(result["correct"]),
        ", ".join(result["missing"]),
        ", ".join(result["mistakes"]),
        feedback
    ])


print("\n===== FINAL REPORT =====")

print("Student:", name)
print("Roll Number:", roll)

attempted = len(results)

print("Attempted Questions:", attempted, "/", len(questions))

if attempted > 0:

    maximum = attempted * 10

    print("Total Marks:", total, "/", maximum)

    print("Percentage:", round(total / maximum * 100, 2), "%")

    # Save results using UTF-8 encoding
    with open("results.csv", "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Name", "Roll Number", "Question", "Answer",
            "Marks", "Correct", "Missing", "Mistakes", "Feedback"
        ])

        writer.writerows(results)

    print("Results saved in results.csv")

else:
    print("No answers were evaluated.")