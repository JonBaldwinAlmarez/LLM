import spanish_word
import random

def quiz(spanish_words):
    random.shuffle(spanish_words)
    score = 0
    wrong = 0

    for word in spanish_words:
        print(f"What is the english translation of '{word['spanish']}'?")
        answer = input("Enter you answer:   ").strip().lower()
        correct_answer = word["english"].lower()

        if wrong >= 5 :
            print("You have 5 mistake study more and try again later!")
            print(f"Quiz finished! Your score: {score}/{len(spanish_words)}")
            break

        elif answer == correct_answer:
            print("correct!\n")
            score +=1

        elif answer != correct_answer:
            print(f"wrong! The correct answer is '{correct_answer}'\n")
            wrong+=1

    print(f"Quiz finished! Your score: {score}/{len(spanish_words)}")

def main():
    print("Welcome to the Spanish Word Quiz!")
    quiz(spanish_word.spanish_words)

if __name__ == "__main__":
    main()