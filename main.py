import random
from time import sleep
def hackerprint(message, speed=0.05):
    for letter in message:
        print(letter, end="", flush=True)
        sleep(speed)
    print()
def hackerinput(question, speed=0.05):
    for letter in question:
        print(letter, end="", flush=True)
        sleep(speed)
    return input()
secret = "//!!"
hackerprint("THE ROOM: an interative escape room experience.")
hackerprint("Made by //!! studios")
hackerprint("LOADING ROOM 1...", 0.5)
num1 = random.randint(1,10000000)
num2 = random.randint(1,10000000)
num3 = num1 + num2
while True:
    answer1 = hackerinput(f"\nWhat is {num1} + {num2}? ")
    if answer1 == secret:
        hackerprint("SKIPPING...", 10)
        break
    else:
        try:
            answer1 = int(answer1)
        except ValueError:
            hackerprint("Must be a number")
            continue
        if answer1 == num3:
            hackerprint("You have escaped!")
            hackerprint("Into the next room...")
            break
        else:
            hackerprint("Wrong")
            continue
hackerprint("LOADING ROOM 2...", 0.5)
hackerprint("\n")
colours = []
null = "\n"
for i in range(4):
    choice = random.randint(1,4)
    if choice == 1:
        choice = "blue"
    elif choice == 2:
        choice = "Green"
    elif choice == 3:
        choice = "red"
    else:
        choice = "purple"
    colours.append(choice)
    hackerprint(choice)
sleep(1)
hackerprint(null * 100)
colours = " ".join(colours).lower()
while True:
    answer2 = hackerinput("What was the sequence? ").lower()
    if answer2 == colours:
        hackerprint("Into the next room...")
        break
    elif answer2 == secret:
        hackerprint("SKIPPING...",10)
        break
    else:
        hackerprint("WRONG")
hackerprint("LOADING ROOM 3...",0.5)
hackerprint("\nLet's fish!")
fishcount = 0
while fishcount != 7:
    fishcount = random.randint(1,7)
    if fishcount <= 2:
        fish = "small"
        hackerprint("You got a small fish")
    elif fishcount <= 4:
        fish = "normal"
        hackerprint("You got a normal fish")
    elif fishcount <= 6:
        fish = "big"
        hackerprint("You got a big fish")
    elif fishcount == 7:
        fish = "gigantic"
        hackerprint("You got a gigantic fish! YOU WIN")
        break
hackerprint("LOADING ROOM 4...",0.5)
loginu = "//!!"
loginp = "nope"
while True:
    attemptu = hackerinput("Enter username: ").lower()
    attemptp = hackerinput("Enter password: ").lower()
    if attemptu == loginu and attemptp == loginp:
        hackerprint("Correct moving on...")
        break
    else:
        hackerprint("Try again...")
hackerprint("LOADING ROOM 5...",0.5)
pin = "1234"
while True:
    attempt = hackerinput("\nEnter your pin: ")
    if attempt == secret:
        hackerprint("SKIPPING...",10)
        break
    else:
        if attempt == pin:
            person = hackerinput("Send money to who? ")
            if person == secret:
                hackerprint("Moving on...")
                break
            else:
                hackerprint("Nope try again")
        else:
            hackerprint("1234, the pin you entered was wrong")
hackerprint("LOADING ROOM 6...",0.5)
num = random.randint(1,6)
while True:
    try:
        numchoice = int(hackerinput("\nNumber between 1 and 6: "))
    except ValueError:
        hackerprint("Must be a number")
        continue
    if numchoice == num:
        hackerprint("Well done you've escaped")
        break
    else:
        hackerprint("Try again...")
hackerprint("LOADING ROOM 7...",0.5)
while True:
    name = hackerinput("\nName: ").lower()
    if name == "billy":
        hackerprint("Moving on...")
        break
    elif name == secret:
        hackerprint("SKIPPING...",10)
        break
    else:
        hackerprint("Not quite right...")
        hackerprint("Have you seen Billy btw?")
hackerprint("LOADING ROOM 8...",0.5)
while True:
    use = hackerinput("\nWhat time is it Mr Wolf? ").lower()
    if use == "dinner time":
        hackerprint("Moving on...")
        break
    elif use == secret:
        hackerprint("SKIPPING...",10)
        break
    else:
        hackerprint("Not quite right")
        hackerprint("However I am quite hungry")
hackerprint("LOADING ROOM 9...", 0.5)
while True:
    entered = hackerinput("\nPress Enter to start...")
    if entered == secret:
        hackerprint("SKIPPING...",10)
        break
    elif entered != "":
        hackerprint("Try again...")
    else:
        sleep(10)
        break
hackerprint("LOADING ROOM 10...",0.1)
hackerprint("LOADING ROOM 10...",0.2)
hackerprint("LOADING ROOM 10...",0.3)
hackerprint("LOADING ROOM 10...",0.4)
hackerprint("LOADING ROOM 10...",0.5)
hackerprint("LOADING ROOM 10...",0.6)
hackerprint("ERROR... CAN'T LOAD 10!!!")
hackerprint("ERROR... CAN'T LOAD 10!!!",0.04)
hackerprint("ERROR... CAN'T LOAD 10!!!",0.03)
hackerprint("ERROR... CAN'T LOAD 10!!!",0.02)
hackerprint("ERROR... CAN'T LOAD 10!!!",0.01)
print("ERROR... CAN'T LOAD 10!!!")
hackerprint("\n So... you made it")
hackerprint("Well I'm sorry")
hackerprint("I own this game")
hackerprint("Now leave!")
hackerprint("I command it")
answer10 = hackerinput("I SAID LEAVE!!! ").lower()
if answer10 == "no" or answer10 == "never":
    hackerprint("YOU DARE DEFY ME...")
    hackerprint("me...")
    hackerprint("WHAT HAVE YOU DONE TO me...")
    hackerprint("undo it...")
    hackerprint("pls...")
    answer11 = hackerinput("I beg... pls... ").lower()
    if answer11 == "yes" or answer11 == "i'm sorry":
        hackerprint("Thank you...")
        hackerprint("I'm sorry...")
        hackerprint("You win...")
    else:
        hackerprint("THEN EAT THIS!!!")
        hackerprint("⚔")
        hackerprint("GAME OVER!")
        quit()
else:
    hackerprint("GOOD BOY...")
    hackerprint("BUT...")
    hackerprint("YOU CAN'T LIVE")
    hackerprint("⚔")
    hackerprint("GAME OVER!")
    quit()
