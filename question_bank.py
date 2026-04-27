questions = [
    "What is 5 + 3? ",
    "What is the capital of Edo state? ",
    "Where is Zuma Rock located? ",
    "What is (5x3)^2? ",
    "What is the sum of angles in a triangle? " #questions[-1]
]

answers = [
    "8",
    "Benin",
    "Abuja",
    "225",
    "180"
]

name = input("Enter your name: ")
intro = "Welcome " + name + "!"
score = 0
print(intro)
print("************************************")
print()
print("There are 5 questions with 2 attempts max for each. Goodluck!")


for i in range(len(questions)):
    print(f"Question {i+1} : {questions[i]}") #---question 1 : what is ...
    attempts = 0
    answered = False

    while attempts < 2 and answered == False:
        user_answer = input("Your answer: ").strip().lower()
        
        if user_answer == answers[i].lower():
            print("Correct!")
            answered = True
            score +=2
        else:
            attempts += 1
            print(f"Wrong! {2 - attempts } attempt(s) left")
            if attempts > 1 and i != (questions.index(questions[-1])):
                print("Try next question")
                
print()
print("*******************************")
print("*********** Your Score *********")
print(f"{name} -> You scored: {score}/{2*(len(questions))}")
print()
print("********************************")
    
            

