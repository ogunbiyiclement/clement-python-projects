questions = ("What is the capital of Nigeria",
            "Who is the president of the USA",
            "What is the largest planet in our solar system",
            "In which year did the Titanic sink",
            "What is the chemical symbol for gold")

options= (("A. Abuja", "B.Lagos", "C.Kano", "D.Ibadan"),
           ("A.Joe Biden", "B.Donald Trump", "C.Barack Obama", "D.George Bush"),
           ("A.Jupiter", "B.Saturn", "C.Mars", "D.Venus"),
           ("A.1912", "B.1910", "C.1914", "D.1908"),
           ("A.Ag", "B.Au", "C.Fe", "D.Cu"))

question_num = 0

score = 0
answers = ("A", "A", "A", "A", "B")



for question in questions:
    print(f"--------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    
    guess = input("Enter your answer (A, B, C, D): ").upper()
    guesses = []
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("Correct answer!")
    
else:
        print("Incorrect answer.")
        print(f"The correct answer is {answers[question_num]}")
question_num += 1

print("--------------------")
print("         RESULTS")
print("--------------------")

print("answers: ", end="")

for answer in answers:
    print(answer, end=" ")
print() 

print("guesses: ", end="")

for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is {score}%")