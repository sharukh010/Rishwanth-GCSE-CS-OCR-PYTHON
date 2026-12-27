"""
User will enter a week number between 1 to 7 
1. monday 
2. tuesday 
... 
7. sunday 
"""
day_number = int(input("Enter day number: "))
day = None 
match day_number: 
    case 1: # what if the value is 1
        day = "Monday"
    case 2: 
        day = "Tuesday"
    case 3: 
        day = "Wednesday"
    case 4: 
        day = "Thursday"
    case 5: 
        day = "Friday"
    case 6: 
        day = "Saturday"
    case 7:
        day = "Sunday"
    case _: # _ is a wild card which can match with any value 
        print("Invalid Day number...")

print(f"Day: {day}")