from display import printify,cp_display_guess,cp_response
def init_computer_range(params):

    printify(f"BOT : think of a number between {params[0][0]}-{params[0][1]} and keep it in your head","yellow")
    low,High=params[0][0],params[0][1]+1
    return low,High

def cp_hint():
    while(True):
        hint=input("A : Yes \nB : High \nC : Low\n")
        hint=hint.upper()
        if hint not in ["A","B","C"]:
            print("Invalid response")
            
        else :
            return hint
        

def cp_update_range(num,hint,low,High):
    
    if hint=="B":
        low=num+1
    elif hint =="C" :
        High=num
    return low,High


def cp_play_round(low,High):

    
    Tries=0
    while(low<High):
        Tries+=1
        num=(low+High)//2
        
        cp_display_guess(num)

        hint=cp_hint()
        cp_response(hint,num)
        if hint=="A":
            return True,num,Tries
        low,High=cp_update_range(num,hint,low,High)
        
    return False,-1,Tries