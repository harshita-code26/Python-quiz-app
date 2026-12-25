# Python-quiz-app
A Python-based interactive quiz application featuring multiple-choice questions, instant feedback, and score tracking. My first Python project.
# Python Quiz Application
# Created by Harshita

print("==============================")
print("      PYTHON QUIZ APP")
print("==============================")

questions = [
    {
        "question": "What is the extension of Python files?",
        "options": ["A. .java", "B. .py", "C. .html", "D. .cpp"],
        "answer": "B"
    },
    {
        "question": "Which function prints output in Python?",
        "options": ["A. input()", "B. print()", "C. show()", "D. display()"],
        "answer": "B"
    },
    {
        "question": "Which keyword defines a function?",
        "options": ["A. function", "B. fun", "C. def", "D. define"],
        "answer": "C"
    },
    {
        "question": "Which symbol is used for comments?",
        "options": ["A. //", "B. #", "C. <!--", "D. **"],
        "answer": "B"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. Boolean", "D. List"],
        "answer": "C"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter A, B, C or D: ").upper().strip()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")
        print("Correct answer:", q["answer"])

print("\nQuiz Completed!")
print("Your Score:", score, "/", len(questions))
print("Thank you for playing!")
