#Quiz App: Designed to create a simple quiz application that allows users to answer multiple-choice questions and receive feedback on their answers.
proceed_status = None
questions = ["What is Capital of India?  \n A. Mumbai \n B. Delhi \n C. Pune",
             "What is the Capital of USA?  \n A. New York \n B. Los Angeles \n C. Washington D.C.",
            "What is the Capital of UK? \n A. London \n B. Manchester \n C. Birmingham",
            "What is 2 + 2? \n A. 3 \n B. 4 \n C. 5",
            "What is 5 * 6? \n A. 30 \n B. 35 \n C. 25",
            "What is 10 / 2? \n A. 2 \n B. 10 \n C. 5"
]
answers = ["B", "C", "A", "B", "A", "C"]
total_count = len(questions)
pass_status = None
score = 0
final_pass_status = None
cut_of_mark = 50
msg = None

def initiate_cert():
    msg = "Congratulations!, You've earned a certificate."
    return (msg)
#Welcome message
print("Welcome to the Quiz App!")

user_input = input("Enter 'p/P' to proceed: ")
if user_input == 'p' or user_input == 'P':
    proceed_status = True
    
print(" ")

#Instructions
if proceed_status == True:
    print("Instructions:")
    print("1. You will be presented with multiple-choice questions.")
    print("2. Type the letter corresponding to your answer and press Enter.")
    print("3. You will receive feedback on your answer after each question.")
    print("4. At the end of the quiz, you will see your total score.")
    print(" ")
    print(" ")

    #Questions
    for item in range(total_count):
        question = questions[item]
        answer = answers[item]

    #User Input
        print(" ")
        user_answer = input("%s \n Enter your answer: " % (question))

    #Answer Evaluation
        if user_answer == answer:
            pass_status = True
        else: 
            pass_status = False

        if pass_status == True:
            score += 1
        print(" ")

    #Repeating steps 5-7 for subsequent questions
    result = "You scored %s out of %s." %(score, total_count)
    score_percent = 100*(score / total_count)

    if score_percent > cut_of_mark:
        final_pass_status = True
    else: 
        final_pass_status = False

    if final_pass_status == True:
        msg = initiate_cert()
    else:
        msg = "No Certificate"
        
    print(result)
    print("Your score percentage is: %s" %(score_percent))
    if msg:
        print(msg)
    print("End of game!")

    #End of Quiz
else: 
    print("Goodbye the game is over!")