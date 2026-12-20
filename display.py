
import config

def printify(text,color="white"):

    colorCode=config.colorCode
    if color in colorCode.keys():
        print(f"\033[{colorCode[color]}m{text}\033[0m")
    else :
        print(text)

def intro_computer_game():
    printify("This tutorial is made so that you learn how to play the guessing game from the BOT","green")


def cp_display_guess(num):
    print(f"BOT : is it {num} ?")


def cp_response(hint,num):
    
    if hint=="A":
        print(f"BOT : I found it")
    elif hint=="B":
        printify("BOT : Ohh it's High !","blue")
    else :
        printify("BOT : Ohh it's Low !","blue")


def intro_message():
    printify("You are a traveler who seek adventurer and your challenge today is to guess the number chosen by the evil chamchoon so you save your friend","green")

def outro_message(status,Score,CpNumber,TryCount):
    if not status:
        printify(f"Game Over you reached your limit of Tries the number was {CpNumber}","red")

        printify("Score : 0%")
    else :
        printify(f"Congratulation Correct Number {CpNumber} you found it in a {TryCount} Tries","green")
            
        printify(f"Score : {Score:.2f}%")

def display_interval(Low,High):
   printify(f"Number is between {Low} and {High}") 


def display_result_computer(status,num,Tries):
    if status:
        printify(f"Number = {num} in {Tries} "+("guess" if Tries==1 else "guesses"),"green")
    else :
        printify("BOT : You contradicted yourself","red")


def show_stats(data):
    
        
    

    print(f"STATS \n")
    printify(f"Game Played => {data["TotalGame"]}","blue")
    printify(f"Total Wins => {data["TotalWins"]}","blue")
    printify(f"Total Loss => {data["TotalLoss"]}","blue")
    printify(f"Win Rate => {data["WinRate"]:.2f}%","blue")
    printify(f"Average Tries of wins => {data["AverageTries"]}" ,"blue")
    printify(f"Best Score => {data["bestScore"]}","blue")
    printify(f"Fewest Tries => {data["fewestTries"]}","blue")
    
    for df,stat in data["stats"].items():
        printify(f"{df} => WIN = {stat["wins"]} | LOSS = {stat["all"]-stat["wins"]}","green")
        streaks=stat["streaks"]
    
        printify(f"{df} win streak {streaks} "+("🔥"*min((streaks//3),3))  ,"yellow")