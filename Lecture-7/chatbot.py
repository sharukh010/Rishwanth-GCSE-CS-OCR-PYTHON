"""
version-1 problems: 
1. case sensitive 
ex: prompt = "What"
    question = "what"
    "what" == "what" ? we removed case by converting both to lower case 
2. space sensitive
ex: prompt = "how are you ? " 
    question = "How are you?" 
    i) to lower 
    "how are you ? " == "how are you?" 
    ii) remove all the spaces 
    "howareyou?" == "howareyou?" 
3. unable to answer partial questions
- we can use membership operator to check for partial questions
4. cannot ask more than one question
- we can add infinite loop 
"""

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


while True: # infinite loop 
    prompt = input("Prompt: ")
    if prompt.lower().replace(" ","") in QUESTION1.lower().replace(" ",""): 
        print(f"Response: {ANSWER1}")
    elif prompt.lower().replace(" ","") in QUESTION2.lower().replace(" ",""): 
        print(f"Response: {ANSWER2}")
    elif prompt.lower().replace(" ","") in QUESTION3.lower().replace(" ",""): 
        print(f"Response: {ANSWER3}")
    elif prompt.lower().replace(" ","") in QUESTION4.lower().replace(" ",""): 
        print(f"Response: {ANSWER4}")
    elif prompt.lower().replace(" ","") in QUESTION5.lower().replace(" ",""): 
        print(f"Response: {ANSWER5}")
    else: 
        print(f"Response: Sorry I couldn't answer this question.")