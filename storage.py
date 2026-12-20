import config
import json
import math
import os 
from datetime import datetime
def generate_template():

    
    return {"version":config.VERSION,"games":[] }

def rename_file(old,new):
    if(os.path.exists(old)):
        try:
            os.rename(old,new)
        except FileNotFoundError :
            print("could not back up the old History")
        except OSError as e :
            print(e)


def load_History():
    History=read_json(config.History_PATH) 
    if not check_History(History):
        rename_file(config.History_PATH,config.History_PATH+".bak"+"_"+datetime.now().strftime("%d-%m-%y_%H-%M-%S"))
        return generate_template()
    return History


def check_recordHistory(History):
    if not {"games","version"} <= History.keys():
        return False
    
    if not isinstance(History["games"],list):
        return False
    if not isinstance(History["version"],int) or isinstance(History["version"],bool):
        return False
    if not History["version"]==config.VERSION:
        return False
    if not all ( isinstance(entries,dict) for entries in History["games"] ):
        return False
    if not all({"won","score","tries","difficulty"} <= entries.keys()    for entries in History["games"]):
        return False
    if not  all(isinstance(entries["won"],bool) and isinstance(entries["score"],(int,float)) and not isinstance(entries["score"], bool) and isinstance(entries["tries"],int) and not isinstance(entries["tries"], bool) and  isinstance(entries["difficulty"], str) and entries["difficulty"] in config.Difficulty.keys() for entries in History["games"] ):
        return False
    if any(math.isnan(entries["score"]) or entries["score"]>config.MAX_SCORE  or entries["score"]<0 or  (entries["score"]==0 and entries["won"]==True) or (entries["score"]>0 and entries["won"]==False)  or  (entries["won"]==False and  entries["tries"]<config.Difficulty[entries["difficulty"]][1] ) or  entries["tries"]<=0 or entries["tries"]>config.Difficulty[entries["difficulty"]][1]  for entries in History["games"] ):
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