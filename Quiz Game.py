#Quiz Game

#Touples
questions = ("Convert Number: V", "Convert Number: VII",
             "Convert Number: IV", "Convert Number: XVIII")

options = (("A. 2", "B. 13", "C. 5", "D. 1"),
           ("A. 3", "B. 4", "C. 24", "D. 7"),
           ("A. 62", "B. 3", "C. 4", "D. 1"),
           ("A. 18", "B. 13", "C. 7", "D. 9"))

#Game Info
answers = ("C", "D", "C", "A")
guesses = []
score = 0
question_number = 0

#loops
print("This is a game when you need to convert Roman numerals into Arabic numerals. \n")
for x in questions:
    print(x)
    for y in options[question_number]:
        print(y)
    print("\n")

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_number]:
        score += 1
        print("Correct!\n")
    else:
        print("Incorrect...\n")
        print(f"{answers[question_number]} is the correct number. \n")
    question_number += 1

#Results
percentage = (score / len(answers)) * 100
print(f"You got {percentage}% correct!")