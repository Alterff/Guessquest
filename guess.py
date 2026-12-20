import random
import sys
from collections import Counter
import json
import os
from datetime import datetime
import math
Difficulty={"Easy":[(1,50),15,(5,20)],"Medium":[(1,100),10,(5,50)],"Hard":[(1,500),8,(5,100)]}
Difficulty_Shortkeys={"E":"Easy","M":"Medium","H":"Hard"}
History_PATH="History.json"
MAX_SCORE=100.0
VERSION=1

def generate_template():

    
    return {"version":VERSION,"games":[] }



def show_menu():

    while(True):
        GameOption=input("A : New Game \nB : Exit\n")
        GameOption=GameOption.upper()
        if(GameOption not in ["A","B"]):
            print("Invalid Option")
        else :
            return GameOption


def exit_game():
    print("Exit Game")
    sys.exit()

def check_recordHistory(History):
    if not {"games","version"} <= History.keys():
        return False
    
    if not isinstance(History["games"],list):
        return False
    if not isinstance(History["version"],int) or isinstance(History["version"],bool):
        return False
    if not History["version"]==VERSION:
        return False
    if not all ( isinstance(entries,dict) for entries in History["games"] ):
        return False
    if not all({"won","score","tries","difficulty"} <= entries.keys()    for entries in History["games"]):
        return False
    if not  all(isinstance(entries["won"],bool) and isinstance(entries["score"],(int,float)) and not isinstance(entries["score"], bool) and isinstance(entries["tries"],int) and not isinstance(entries["tries"], bool) and  isinstance(entries["difficulty"], str) and entries["difficulty"] in Difficulty.keys() for entries in History["games"] ):
        return False
    if any(math.isnan(entries["score"]) or entries["score"]>MAX_SCORE  or entries["score"]<0 or  (entries["score"]==0 and entries["won"]==True) or (entries["score"]>0 and entries["won"]==False)  or  (entries["won"]==False and  entries["tries"]<Difficulty[entries["difficulty"]][1] ) or  entries["tries"]<=0 or entries["tries"]>Difficulty[entries["difficulty"]][1]  for entries in History["games"] ):
        return False
    return True
        


def check_History(History):
    if History is None :
        return False
    if not isinstance(History,dict) :
        return False
    if not check_recordHistory(History):
        return False
    
    return True



def rename_file(old,new):
    if(os.path.exists(old)):
        try:
            os.rename(old,new)
        except FileNotFoundError :
            print("could not back up the old History")
        except OSError as e :
            print(e)


def load_History():
    History=read_json(History_PATH) 
    if not check_History(History):
        rename_file(History_PATH,History_PATH+".bak"+"_"+datetime.now().strftime("%d-%m-%y_%H-%M-%S"))
        return generate_template()
    return History

def read_json(path):
    try:
        with open(path,"r",encoding="utf-8") as f:
            file=json.load(f)
        return file
    except FileNotFoundError :
        return None
    except OSError as e :
        print(e)
        return None
    except json.JSONDecodeError :
        print("Invalid Json")
        return None
    

def write_json(path,data):
    with open(path,"w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False)

def stat_division(number1,number2):
    if number2==0:
        return number1
    else :
        return number1/number2

def compute_streak_bydifficulty(History,stats):
    for difficulty in stats.keys():
        for i in range(len(History["games"])-1,-1,-1):
            if History["games"][i]["won"]  :
                
                stats[difficulty]["streaks"]+=History["games"][i]["difficulty"]==difficulty

            
            elif History["games"][i]["difficulty"]==difficulty:
                break
    
def init_stats():
    stats={ k : {}  for k in Difficulty.keys()}
    
    for key in stats:
        for sub_key in ["all","wins","streaks"]:
            
            stats[key][sub_key]=0
    return stats

def count_games_bydifficulty(History,stats):
    
            
    for game in History["games"]:
        
        stats[game["difficulty"]]["all"]+=1
        stats[game["difficulty"]]["wins"]+=game["won"]
    

    

def get_totalgame(stats):
    return sum(stats[i]["all"] for i in stats.keys())

def get_totalwins(stats):
    return sum(stats[i]["wins"] for i in stats.keys())
def get_bestscore(History):
    return max((entries["score"] for entries in History["games"]),default="N/A")

def get_fewestries(History):
    return min((entries["tries"] for entries in History["games"] if entries["won"]),default="N/A")
def get_averagetries(TotalWins,History):
    if TotalWins>0:
        return sum(entries["tries"] for entries in History["games"] if entries["won"] )//TotalWins
    else:
        return "N/A" 



def compute_stats(History):
    stats=init_stats()
    count_games_bydifficulty(History,stats)
    compute_streak_bydifficulty(History,stats)
    TotalGame=get_totalgame(stats)
    TotalWins=get_totalwins(stats)
    TotalLoss=TotalGame-TotalWins
    WinRate=stat_division(TotalWins,TotalGame)*100
    bestScore=get_bestscore(History)
    fewestTries=get_fewestries(History)
    
    AverageTries=get_averagetries(TotalWins,History) 
    
    return {
        "TotalGame":TotalGame,
        "TotalWins":TotalWins,
        "TotalLoss":TotalLoss,
        "WinRate":WinRate,
        "AverageTries":AverageTries,
        "bestScore":bestScore,
        "fewestTries":fewestTries,
        "stats":stats
    }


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
    
        
    


def get_guess(lowerNum,upperNum):
    while(True):
        try:
            guess=int(input("Type a guess Bro : "))
            if(guess < lowerNum or guess >upperNum):
                print("Retry number is not in the interval")
                continue
        except ValueError:
            print("Put a valid Number Retrying ...")
            continue


        return guess


def get_hint(UserNum,CpNum,Thresh):
    distance=abs(UserNum-CpNum)
    closeThresh,FarThresh=Thresh
    if distance<=closeThresh :
        distHint="Very Close!"
    elif distance>=FarThresh:
        distHint="Freezing"
    else :
        distHint=""
    direction="High" if UserNum>CpNum else "Low"
    
        
    return (direction+" "+distHint).strip()
    

def printify(text,color="white"):

    colorCode={"blue":"34","green":"32","yellow":"33","red":"31"}
    if color in colorCode.keys():
        print(f"\033[{colorCode[color]}m{text}\033[0m")
    else :
        print(text)
    

def intro_message():
    printify("You are a traveler who seek adventurer and your challenge today is to guess the number chosen by the evil chamchoon so you save your friend","green")

def outro_message(status,Score,CpNumber,TryCount):
    if not status:
        printify(f"Game Over you reached your limit of Tries the number was {CpNumber}","red")

        printify("Score : 0%")
    else :
        printify(f"Congratulation Correct Number {CpNumber} you found it in a {TryCount} Tries","green")
            
        printify(f"Score : {Score:.2f}%")

def setup_round(params):
    lowerNum,upperNum,MaxTry,Thresh=params[0][0],params[0][1],params[1],params[2]
    
    CpNumber=random.randint(lowerNum,upperNum)
    settings ={
        "ComputerNumber":CpNumber, 
        "MaximumTries":MaxTry,
        "lowerNumber":lowerNum,
        "upperNumber":upperNum,
        "Threshold":Thresh
    }
    return settings


def calculate_score(tries_used,max_tries,status):
    if not status:
        return 0
    score=MAX_SCORE
    
    score-=(tries_used-1)*(score/max_tries)
    
    return score

def play_round(settings):
    
    

    for TryCount in range(1,settings["MaximumTries"]+1):
        UsNumber=get_guess(settings["lowerNumber"],settings["upperNumber"])
        triesLeft=settings["MaximumTries"]-TryCount
        if(UsNumber==settings["ComputerNumber"]):
            break
        
            
        Hint=get_hint(UsNumber,settings["ComputerNumber"],settings["Threshold"])
        
        printify(Hint,"blue")

        printify(f"Tries left : {triesLeft}","yellow")
        

    
    Won=UsNumber==settings["ComputerNumber"]
    
    
    return (Won,TryCount)
    
    
        

    
def choose_difficulty():
    while(True):
        DifficultyOption=input("Choose Difficulty : \nE : Easy\nM : Medium\nH : Hard\n")
        DifficultyOption=DifficultyOption.upper()
        if(DifficultyOption in ["E","M","H"]):
            DifficultyOption=Difficulty_Shortkeys[DifficultyOption]
            params=Difficulty[DifficultyOption]
            return DifficultyOption,params
        else:
            printify("Invalid Option")
            continue 

def display_interval(Low,High):
   printify(f"Number is between {Low} and {High}") 

def play_game(History):
    
    DifficultyOption,parameters=choose_difficulty()
    intro_message()
    settings=setup_round(parameters)
        
    display_interval(settings["lowerNumber"],settings["upperNumber"])
    Won,TryCount=play_round(settings)
    score=calculate_score(TryCount,settings["MaximumTries"],Won)
    outro_message(Won,score,settings["ComputerNumber"],TryCount)
    

    History["games"].append({"won":Won,"score":score,"tries":TryCount,"difficulty":DifficultyOption})
    

    write_json(History_PATH,History)




def main():
    
    History=load_History()
    while(True):
        GameOption=show_menu()
        if GameOption=="B":
            data=compute_stats(History)
            show_stats(data)
            exit_game()
        else :
            play_game(History)

if __name__ == "__main__":
    main()
    
        
    


