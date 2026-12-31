
import random
from pathlib import Path


# Find questions.txt in the same folder as this Python file
QUESTIONS_FILE = Path(__file__).with_name("questions.txt")


# Step 1: Convert comma-separated answers into a list
def get_accepted_answers(answer_text):
    return [
        answer.strip().lower()
        for answer in answer_text.split(",")
        if answer.strip()
    ]


# Step 2: Load questions from the text file
def load_questions(path):
    questions = []

    with open(path, "r", encoding="utf-8-sig") as file:
        for line in file:
            parts = line.strip().split("|")

            # Skip incorrectly formatted lines
            if len(parts) != 2:
                continue

            question = parts[0].strip()
            answers = get_accepted_answers(parts[1])

            # Skip empty questions or answers
            if not question or not answers:
                continue

            questions.append({
                "question": question,
                "answers": answers
            })

    return questions


# Step 3: Ask a question and check the answer
def ask_question(q):
    print(q["question"])

    user_answer = input("Your answer: ").strip().lower()

    return user_answer in q["answers"]


# Step 4: Run one quiz round
def run_quiz():
    try:
        questions = load_questions(QUESTIONS_FILE)

    except FileNotFoundError:
        print("Error: questions.txt was not found!")
        return

    if not questions:
        print("No valid questions found!")
        return

    random.shuffle(questions)

    print("\n===== Welcome to QuizCraft! =====")
    print(f"Total questions available: {len(questions)}")

    # Ask how many questions the user wants
    while True:
        try:
            total = int(input("How many questions do you want to answer? "))

            if 1 <= total <= len(questions):
                break

            print(f"Please enter a number between 1 and {len(questions)}.")

        except ValueError:
            print("Please enter a valid number.")

    selected_questions = questions[:total]

    score = 0
    wrong_answers = []

    # Ask selected questions
    for q in selected_questions:
        print("\n-----------------------------")

        if ask_question(q):
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")
            wrong_answers.append(q)

    # Display final results
    percentage = (score / total) * 100

    print("\n===== Quiz Results =====")
    print(f"Your score: {score}/{total}")
    print(f"Percentage: {percentage:.2f}%")

    # Review incorrect answers
    if wrong_answers:
        print("\n===== Review Incorrect Answers =====")

        for q in wrong_answers:
            print(f"Question: {q['question']}")
            print(f"Correct answer: {' or '.join(q['answers'])}")
    else:
        print("\nExcellent! All your answers were correct!")


# Step 5: Allow the user to play again
def main():
    while True:
        run_quiz()

        play_again = input("\nPlay again? (y/n): ").strip().lower()

        if play_again != "y":
            print("Thank you for playing QuizCraft!")
            break


# Step 6: Start the program
if __name__ == "__main__":
    main()
