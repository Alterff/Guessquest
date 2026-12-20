import random
from collections import Counter
Difficulty={"Easy":[(1,50),15],"Medium":[(1,100),10],"Hard":[(1,500),8]}
Difficulty_Shortkeys={"E":"Easy","M":"Medium","H":"Hard"}
Hint=("Low but Very Close!","High but Very Close!","Too High Freezing","Too Low Freezing","Too Low","Too High")
History={"Easy":[],"Medium":[],"Hard":[]}
params=[]
Score=100.0

GameOption=show_menu()
if GameOption=="B":
    print(f"STATS :\nDifficulty :")
        
    StatsBydifficulty={
            k:Counter(t[0] for t in triplet)  for k,triplet in History.items()
    }
    for stats in StatsBydifficulty:
        print(f"{stats} => WIN = {StatsBydifficulty[stats]["WIN"]} | LOSS = {StatsBydifficulty[stats]["LOSS"]}")
    
    print("Exit Game")
    exit()
else :
    while(True):
        DifficultyOption=input("Choose Difficulty : \nE : Easy\nM : Medium\nH : Hard\n")
        DifficultyOption=DifficultyOption.upper()
        if(DifficultyOption in ["E","M","H"]):
            DifficultyOption=Difficulty_Shortkeys[DifficultyOption]
            params=Difficulty[DifficultyOption]
            break
        else:
            print("Invalid Option")
            continue 


while(True):
    GameOption=input("A : New Game \nB : Exit\n")
    GameOption=GameOption.upper()
    if(GameOption not in ["A","B"]):
        print("Invalid Option")
        
    elif GameOption=="B":
        print(f"STATS :\nDifficulty :")
        
        StatsBydifficulty={
            k:Counter(t[0] for t in triplet)  for k,triplet in History.items()
        }
        for stats in StatsBydifficulty:
            print(f"{stats} => WIN = {StatsBydifficulty[stats]["WIN"]} | LOSS = {StatsBydifficulty[stats]["LOSS"]}")
    
        print("Exit Game")
        exit()
    else:
        while(True):
            DifficultyOption=input("Choose Difficulty : \nE : Easy\nM : Medium\nH : Hard\n")
            DifficultyOption=DifficultyOption.upper()
            if(DifficultyOption in ["E","M","H"]):
                DifficultyOption=Difficulty_Shortkeys[DifficultyOption]
                params=Difficulty[DifficultyOption]
                break
            else:
                print("Invalid Option")
                continue

        
    
    while (GameOption=="A"):
        play_round()
        """print("\033[32myou are a traveler who seek adventurer and your challenge today is to guess the number chosen by the evil chamchoon so you save your friend \033[0m")
        lowerNum,upperNum=params[0][0],params[0][1]
        MaxTry=params[1]
        Penalty=Score/MaxTry
        CpNumber=random.randint(lowerNum,upperNum)
        TryCount=0
        UsNumber=-1
        while(UsNumber!=CpNumber and MaxTry>0):
        
            try :
                UsNumber=int(input("Type a guess Bro : "))
            except ValueError :
                print("Put a valid Number Retrying ...")
                continue
        
            TryCount+=1
            MaxTry-=1
            

           
            
            if(UsNumber<CpNumber):
                
                
                print(f"\033[34m{Hint[0]}\033[0m" if(abs(CpNumber-UsNumber)<5) else f"\033[34m{Hint[3]}\033[0m" if (abs(CpNumber-UsNumber)>50) else f"\033[34m{Hint[4]}\033[0m"  )
            elif (UsNumber>CpNumber):
                print(f"\033[34m{Hint[1]}\033[0m" if(abs(CpNumber-UsNumber)<5) else f"\033[34m{Hint[2]}\033[0m" if (abs(CpNumber-UsNumber)>50) else f"\033[34m{Hint[5]}\033[0m"  )
                


            if(UsNumber!=CpNumber):
                print(f"\033[33mTries left : {MaxTry}\033[0m")
                Score-=Penalty



        if(MaxTry<=0 and UsNumber!=CpNumber):
            print("\033[031mGame Over you reached your limit of Tries\033[0m")
            print("Score : 0%")
            History[DifficultyOption].append(("LOSS",0,TryCount))
            
            
            


                
        else :    
            print(f"\033[32mCongratulation Correct Number {CpNumber} you found it in a {TryCount} Tries\033[0m")
            
            print(f"Score : {Score:.2f}%")
            History[DifficultyOption].append(("WIN",Score,TryCount))
        break """
    
       
    

def get_guess():
    return int(input("Type a guess Bro : "))


def play_round():
    
    
    print("\033[32myou are a traveler who seek adventurer and your challenge today is to guess the number chosen by the evil chamchoon so you save your friend \033[0m")
    lowerNum,upperNum=params[0][0],params[0][1]
    MaxTry=params[1]
    Penalty=Score/MaxTry
    CpNumber=random.randint(lowerNum,upperNum)
    TryCount,UsNumber=0,-1
        
    while(UsNumber!=CpNumber and MaxTry>0):
        
        try :
            UsNumber=get_guess()
        except ValueError :
            print("Put a valid Number Retrying ...")
            continue
        
        TryCount+=1
        MaxTry-=1
            

           
            
        if(UsNumber<CpNumber):
                
                
            print(f"\033[34m{Hint[0]}\033[0m" if(abs(CpNumber-UsNumber)<5) else f"\033[34m{Hint[3]}\033[0m" if (abs(CpNumber-UsNumber)>50) else f"\033[34m{Hint[4]}\033[0m"  )
        elif (UsNumber>CpNumber):
            print(f"\033[34m{Hint[1]}\033[0m" if(abs(CpNumber-UsNumber)<5) else f"\033[34m{Hint[2]}\033[0m" if (abs(CpNumber-UsNumber)>50) else f"\033[34m{Hint[5]}\033[0m"  )
                


        if(UsNumber!=CpNumber):
            print(f"\033[33mTries left : {MaxTry}\033[0m")
            Score-=Penalty



    if(MaxTry<=0 and UsNumber!=CpNumber):
        print("\033[031mGame Over you reached your limit of Tries\033[0m")
        print("Score : 0%")
        History[DifficultyOption].append(("LOSS",0,TryCount))

    else :    
        print(f"\033[32mCongratulation Correct Number {CpNumber} you found it in a {TryCount} Tries\033[0m")
            
        print(f"Score : {Score:.2f}%")
        History[DifficultyOption].append(("WIN",Score,TryCount))
    
def show_menu():
    while(True):
        GameOption=input("A : New Game \nB : Exit\n")
        GameOption=GameOption.upper()
        if(GameOption not in ["A","B"]):
            print("Invalid Option")
        else :
            return GameOption