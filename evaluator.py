from preprocessing import preprocess, contains_phrase
from ollama import chat


def evaluate_answer(answer, question):

    answer = preprocess(answer)

    correct = []
    missing = []
    mistakes = []

    total_weight = sum(
        concept["weight"]
        for concept in question["concepts"]
    )

    earned = 0

    for concept in question["concepts"]:

        found = any(
            contains_phrase(answer, keyword)
            for keyword in concept["keywords"]
        )

        if found:
            correct.append(concept["name"])
            earned += concept["weight"]

        else:
            missing.append(concept["name"])

    for wrong in question["wrong"]:

        if contains_phrase(answer, wrong):
            mistakes.append(wrong)

    penalty = min(len(mistakes) * 2, 4)

    marks = max(
        0,
        round((earned / total_weight) * 10 - penalty, 2)
    )

    return {
        "marks": marks,
        "correct": correct,
        "missing": missing,
        "mistakes": mistakes
    }


# Generative AI Feedback using Ollama

def generate_ai_feedback(question, answer, result):

    prompt = f"""
    You are an AI educational assistant.

    Question: {question}
    Student Answer: {answer}

    Marks: {result['marks']}/10
    Correct Concepts: {result['correct']}
    Missing Concepts: {result['missing']}
    Mistakes: {result['mistakes']}

    Generate simple and personalized feedback.

    Explain what the student did correctly,
    what is missing, and how to improve.

    Keep the feedback short and easy to understand.
    """

    response = chat(
        model="gemma3:1b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content