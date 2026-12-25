
questions = [
    {
        "question": "What is Python?",
        "options": ["A snake", "A programming language", "A game", "A browser"],
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "@@"],
        "answer": "B"
    },
    {
        "question": "Which function is used to display output?",
        "options": ["input()", "print()", "show()", "display()"],
        "answer": "B"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "bool", "list"],
        "answer": "C"
    },
    {
        "question": "Which keyword is used for a loop?",
        "options": ["repeat", "for", "looping", "again"],
        "answer": "B"
    }
]

score = 0

print("Welcome to Python Quiz App!")
print("---------------------------")

for question in questions:
    print("\n" + question["question"])

    for i, option in enumerate(question["options"]):
        print(chr(65 + i) + ".", option)

    answer = input("Enter your answer (A/B/C/D): ").upper()

    if answer == question["answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")

print("\nQuiz Completed!")
print("Your Score:", score, "/", len(questions))
