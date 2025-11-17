Runs = 0
win = False

answer = "black"
answer_list = list(answer)

guess_history = []
response_history = ["blank", "blank", "blank", "blank", "blank"]
example_response_history = ["green", "green", "green", "green", "green"]


for i in range(6):
    guess = input("what is your " + str(i+1) + " guess <  ")
    guess_history.append(guess)
    guess_list = list(guess)
    for i in range(5):
        cal = answer_list[Runs]
        cgl = guess_list[Runs]
        #print(cal)
        #print(cgl)
        if cgl == cal:
            response_history[Runs] = "green"
        elif cgl in answer_list:
            response_history[Runs] = "yellow"
        else:
            response_history[Runs] = "gray"
        Runs += 1

    if response_history == example_response_history:
        win = True
        break
    print(response_history)
    Runs = 0

if win == True:
    print("You Won!   (or cheated)")
else:
    print("Your bad at wordle")

