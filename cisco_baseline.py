# Cisco Ideathon - Networking Baseline Assessment
# Domain 3: Emerging Technologies
questions = [
    {
        "question": "What does IP stand for?",
        "answer": "internet protocol"
    },
    {
        "question": "What does DNS stand for?",
        "answer": "domain name system"
    },
    {
        "question": "Which protocol is used for secure web communication?",
        "answer": "https"
    }
]
score = 0
print("===== CISCO NETWORKING BASELINE TEST =====")
for i, item in enumerate(questions, start=1):
    print("\nQuestion", i, ":", item["question"])
    user_answer = input("Your Answer: ").strip().lower()

    if user_answer == item["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect. Correct answer:", item["answer"])
print("\n===== BASELINE RESULT =====")
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Score:", score, "/", len(questions))
percentage = (score / len(questions)) * 100
print("Percentage:", round(percentage, 2), "%")
