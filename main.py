from questions import quiz

def game():
    while True:
        print("======================================================================================")
        print("                                  QUIZ GAME                                           ")
        print("======================================================================================")
        print("ARE YOU READY TO PLAY")

        print("START QUIZ")
        print("EXIT")
        user=input("Enter choice:").upper()
        if user=="START QUIZ"or user=="START":
            score=0
            for index, question in enumerate(quiz, start=1):
                print(f"Question {index}/{len(quiz)}")
                print("->",question["question"])
                print()
                for option in question["options"]:
                    print(option)
                print()
                user_answer=input("Enter Answer:").upper()
                if user_answer==question["answer"]:
                    print("correct answer +1")
                    score+=1
                    print()
                else:
                    print("wrong answer")
                    print("Correct answer:", question["answer"])
            total_questions=len(quiz)
            percentage=(score/total_questions)*100

            print("========================================================")

            print("                       Result                           ")
                
            print("========================================================")

            print("Total Questions :",total_questions)
            print("Correct Answers :",score)
            print("Wrong Answers   :",total_questions-score)
            print("Score           :",score)
            print("Percentage      :",int(percentage),"%")

            if percentage >= 80:
                print("Excellent work!")

            elif percentage >= 60:
                print("Good work!")

            else:
                print("Need more practice")

            print("========================================================")

            replay=input("Do you want to Replay?Yes/No: ").upper()
            print()
            if replay=="YES":
                continue
            else:
                print("THANKS FOR PLAYING ;)")
                break

    
        else:
            print("EXITING..........")
            quit()
game()
                
