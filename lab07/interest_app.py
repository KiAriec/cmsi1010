print('Welcome to the interest app!')

def show_help():
    print("Type 'help' to get a list of all the things you can do")
    print("Type 'Compute' to compute final balence")
    print("Type 'Too see how long it will take you to reach your goal")
    print("Type 'bye' to leave the zoo and exit the program")

def years_to_reach_goal(start, interest_rate, tax_rate, deposit, goal):
    years = 0
    balance = start
    while balance < goal:
        interest_earned = balance * interest_rate
        taxes = interest_earned * tax_rate
        balance += (interest_earned - taxes + deposit)
        years += 1
    return years

keep_going = True
while keep_going:
    response = input("What would you like to do? ")
if response == "help":
    show_help()