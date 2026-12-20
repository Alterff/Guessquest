
import config
from display import printify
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


def calculate_score(tries_used,max_tries,status):
    if not status:
        return 0
    score=config.MAX_SCORE
    
    score-=(tries_used-1)*(score/max_tries)
    
    return score