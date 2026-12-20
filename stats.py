import config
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

def count_games_bydifficulty(History,stats):
    
            
    for game in History["games"]:
        
        stats[game["difficulty"]]["all"]+=1
        stats[game["difficulty"]]["wins"]+=game["won"]



def init_stats():
    stats={ k : {}  for k in config.Difficulty.keys()}
    
    for key in stats:
        for sub_key in ["all","wins","streaks"]:
            
            stats[key][sub_key]=0
    return stats


    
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


