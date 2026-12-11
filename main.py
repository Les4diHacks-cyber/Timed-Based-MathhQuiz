# ---------TIMED BASED MATH QUIZ----------
import random
import time

signs = ['*', '/', '+', '-']
score = 0

def addition(score, x, y):
    results = x + y
    print(f"What is the addition of: {x} + {y}")
    user_answer = int(input("Please enter the answer: "))

    if user_answer == results:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The answer was {results}\n")
    return score

def division(score, x, y):
    # Multiply x and y first so division always results in a clean whole number
    dividend = x * y
    results = x
    print(f"What is the division of: {dividend} / {y}")
    user_answer = int(input("Please enter the answer: "))

    if user_answer == results:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The answer was {results}\n")
    return score

def subtraction(score, x, y):
    results = x - y
    print(f"What is the subtraction of: {x} - {y}")
    user_answer = int(input("Please enter the answer: "))

    if user_answer == results:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The answer was {results}\n")
    return score

def multiplication(score, x, y):
    results = x * y
    print(f"What is the multiplication of: {x} * {y}")
    user_answer = int(input("Please enter the answer: "))

    if user_answer == results:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The answer was {results}\n")
    return score

print("Time Based Math Quiz")
print("--------------------")
input("Press Enter to start the timer...")

# Start the stopwatch
start_time = time.time()

for sign in signs:
    # Generate fresh random numbers for every single question
    x = random.randint(1, 20)
    y = random.randint(1, 20)

    if sign == '*':
        score = multiplication(score, x, y)
    elif sign == '/':
        score = division(score, x, y)
    elif sign == '+':
        score = addition(score, x, y)
    else:
        score = subtraction(score, x, y)

# Stop the stopwatch and calculate total seconds
end_time = time.time()
total_time = round(end_time - start_time, 2)

print("--------------------")
print(f"Quiz Complete! Your final score is: {score}/{len(signs)}")
print(f"Total time taken: {total_time} seconds")
