import random
import sys
from collections import Counter
import json
import os
from datetime import datetime
import math
import config
from storage import generate_template,rename_file,load_History,check_recordHistory,check_History,write_json,read_json
from display import printify,intro_computer_game,cp_display_guess,cp_response,intro_message,outro_message,display_interval,display_result_computer,show_stats
from stats import stat_division,compute_streak_bydifficulty,count_games_bydifficulty,compute_stats,get_averagetries,get_fewestries,get_bestscore,get_totalwins,get_totalgame,init_stats
from bot import init_computer_range,cp_hint,cp_update_range,cp_play_round
from player import play_round,get_hint,get_guess,calculate_score
def show_menu():

    while(True):
        GameOption=input("A : New Game \nB : Exit\n")
        GameOption=GameOption.upper()
        if(GameOption not in ["A","B"]):
            print("Invalid Option")
        else :
            return GameOption

def choose_game():
    while(True):

        ChosenGame=input("A : Guess the number\nB : BOT Guess your number\n")
        ChosenGame=ChosenGame.upper()
        if (ChosenGame not in ["A","B"]):
            print("Invalid Option")
        else :
            return ChosenGame

def exit_game():
    print("Exit Game")
    sys.exit()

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

def choose_difficulty():
    while(True):
        DifficultyOption=input("Choose Difficulty : \nE : Easy\nM : Medium\nH : Hard\n")
        DifficultyOption=DifficultyOption.upper()
        if(DifficultyOption in ["E","M","H"]):
            DifficultyOption=config.Difficulty_Shortkeys[DifficultyOption]
            params=config.Difficulty[DifficultyOption]
            return DifficultyOption,params
        else:
            printify("Invalid Option")
            continue 

def play_game_computer_guesser():
    _,params=choose_difficulty()
    intro_computer_game()
    low,High=init_computer_range(params)
    status,num,Tries=cp_play_round(low,High)
    display_result_computer(status,num,Tries)

def play_game_user_guesser(History):
    
    DifficultyOption,parameters=choose_difficulty()
    intro_message()
    settings=setup_round(parameters)
        
    display_interval(settings["lowerNumber"],settings["upperNumber"])
    Won,TryCount=play_round(settings)
    score=calculate_score(TryCount,settings["MaximumTries"],Won)
    outro_message(Won,score,settings["ComputerNumber"],TryCount)
    

    History["games"].append({"won":Won,"score":score,"tries":TryCount,"difficulty":DifficultyOption})
    

    write_json(config.History_PATH,History)

def main():
    
    History=load_History()
    while(True):
        GameOption=show_menu()
        if GameOption=="B":
            data=compute_stats(History)
            show_stats(data)
            exit_game()
        else :
            ChosenGame=choose_game()
            if ChosenGame=="A":
                play_game_user_guesser(History)
            else:
                play_game_computer_guesser()
if __name__ == "__main__":
    main()
    
        
    


