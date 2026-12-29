

# knowledge base 
QUESTION1  = "What is 2+2?"
ANSWER1 = "It is 4."

QUESTION2 = "Is time travel real?"
ANSWER2 = "No, practially its not possible."

QUESTION3 = "What is the capital of France?"
ANSWER3 = "It is Paris."

QUESTION4 = "Which currency does US use?"
ANSWER4 = "It is dollars $."

QUESTION5 = "Who owns the company Play station?"
ANSWER5 = "Sony owns the Play station company."

prompt = input("Prompt: ")

if prompt == QUESTION1: 
    print(f"Response: {ANSWER1}")
elif prompt == QUESTION2: 
    print(f"Response: {ANSWER2}")
elif prompt == QUESTION3: 
    print(f"Response: {ANSWER3}")
elif prompt == QUESTION4: 
    print(f"Response: {ANSWER4}")
elif prompt == QUESTION5: 
    print(f"Response: {ANSWER5}")
else: 
    print(f"Response: Sorry I couldn't answer this question.")