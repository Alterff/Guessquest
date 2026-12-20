from guess import calculate_score,stat_division,get_hint,check_History,cp_update_range
import pytest 

@pytest.mark.parametrize(
        "arg1,arg2,arg3,expected",
       [
        (3,15,False,0),
        (8,10,True,30),
        (1,1,True,100),
        (5,5,True,20)
       ]
    )
    

def test_calculate_score(arg1,arg2,arg3,expected):
    
    
    assert calculate_score(arg1,arg2,arg3)==expected
    

@pytest.mark.parametrize(
        "arg1,arg2,expected",
       [
        (3,0,3),
        (0,1,0),
        (0,0,0),
        (3,4,0.75)
       ]
    )


def test_stat_division(arg1,arg2,expected):
    assert stat_division(arg1,arg2)==expected


@pytest.mark.parametrize(
    "UserNum,CpNum,Thresh,expected",
    [
        (5,10,(5,15),"Low Very Close!"),
        (5,10,(2,5),"Low Freezing"),
        (10,5,(5,5),"High Very Close!")
    ]




)
def test_get_hint(UserNum,CpNum,Thresh,expected):
    assert(get_hint(UserNum,CpNum,Thresh))==expected


History_v1={"version": 1, "game": [{"won": True, "score": 66.66666666666666, "tries": 6, "difficulty": "Easy"}]}
History_v2={"version": 1, "games": [{"won": 1, "score": 66.66666666666666, "tries": 6, "difficulty": "Easy"}]}
History_v3={"version": 1, "games": [{"won": True, "score": 0, "tries": 6, "difficulty": "Easy"}]}
History_v4={"version": 1, "games": [{"won": True, "score": 66.66666666666666, "tries": 6, "difficulty": "God"}]}
History_v5={"version": 1, "games": [{"won": True, "score": 66.66666666666666, "tries": 35, "difficulty": "Easy"}]}
History_v6={"version": 1, "games": [{"won": False, "score": 50, "tries": 6, "difficulty": "Medium"}]}
History_v7={"version": 1, "games": [{"won": False, "score": 0, "tries": 6, "difficulty": "Medium"}]}
History_v8={"version": 1, "games": [{"won": False, "score": 0, "tries": 10, "difficulty": "Medium"}]}
History_v9={"version": 1, "games": [{"won": True, "score": 10, "tries": 85, "difficulty": "Hard"}]}

@pytest.mark.parametrize(
    "History,expected",
    [
        (History_v1,False),
        (History_v2,False),
        (History_v3,False),
        (History_v4,False),
        (History_v5,False),
        (History_v6,False),
        (History_v7,False),
        (History_v8,True),
        (History_v9,False),
        ]
)

def test_check_History(History,expected):
    assert(check_History(History))==expected


@pytest.mark.parametrize(
    "num,hint,low,High,expected",
    [
        (13,"C",5,25,(5,13)),
        (2,"B",1,3,(3,3))
    ]
    
)

def test_cp_update_range(num,hint,low,High,expected):
    
    assert cp_update_range(num,hint,low,High)==expected



