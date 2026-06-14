score = 0

print("Welcome to the General Knowledge Quiz!")
print("Answer the following 3 questions.\n")

answer1 = input("Q1. What is the nearest star outside our solar system? ")
answer1 = answer1.strip().lower()

if answer1 == "proxima centauri":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Proxima Centauri.\n")

answer2 = input("Q2. Which philosopher introduced the theory of eternal forms? ")
answer2 = answer2.strip().lower()

if answer2 == "plato":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Plato.\n")

answer3 = input("Q3. Who wrote 'Critique of Pure Reason'? ")
answer3 = answer3.strip().lower()

if answer3 == "immanuel kant":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Immanuel Kant.\n")

print("Quiz Completed!")
print(f"Your final score is: {score:>2}/3")