import random
from game_helper.game_validation import finish_round,is_property,is_tax_place,his_property,no_owner,lost,can_pay,is_jail
from data_base.board import board
from printer.user_input import get_answer,get_name

def get_players():
    flag = True
    players = []
    while flag:
        name = get_name()
        if name == "none":
            flag = False
        else:
           restart_player(players,name)
    return players


def check_winner(players):
    if len(players) == 1:
        return True
    return


def get_current_player(players:list):
    current = players.pop()
    players.insert(0,current)
    return current


def restart_player(players:list[dict],name):
    players.append({"name":name,"balance":1500,"position":0,"jail":False,"property":[]})
    return True


def roll_dice(player:dict):
    if not player["jail"]:
        input("press enter roll:")
        d1 = random.randint(1,6)
        d2 =  random.randint(1,6)
        print(f"the dice results are: {d1} | {d2}")
        return d1 + d2
    print("you are currently in jail plese wait to next turn!!")
    player["jail"] = False
    return


def move(player:dict,dice):
    if finish_round(player,dice):
        player["position"] =  player["position"] + dice - len(board)
        # player["balance"] += 200
        print("you finished a round you have an additonal 200 NIS")
    else:
        player["position"] += dice
    print(f"landed on : {board[player["position"]]["name"]}")
    return True


def place_operator(player):
    i = player["position"]

    if is_jail(board[i]):
        player["jail"] = True
        return True

    if is_tax_place(board[i]):
        res = pay(player,board[i],"amount")
        print(player["name"]," paid ",board[i]["amount"]," in taxes")
        if lost(res):
            return
        return True

    if is_property(board[i]):
        if his_property(player,board[i]):
            print(player["name"],"landed on his property")
            return True
        if no_owner(board[i]):
            if can_pay(player["balance"],board[i]["price"]):   
                if buy_propery_operator(player,board[i]):
                    print(player['name'],"bought",board[i]["name"])
                    return True
                return True
            return True

        res= pay(player,board[i],"rent")
        print(player["name"],"paid rent: ",board[i]["rent"]," to ",board[i]["owner"])

        if lost (res):
            return
        return True
    return True


def buy_propery_operator(player,place):
    ans = get_answer(place["name"],place["price"])
    if ans == "n":
        return
    pay(player,place,"price")
    place["owner"] = player["name"]
    player["property"].append(place["name"])
    return  True


def pay(player:dict,place:dict,key):
    if place[key] > player["balance"]:
        return "end"
    else:
        player["balance"] -= place[key]
    return   

def remove_player(current,players:list):
    players.remove(current)
    return


def update_board(propperties:list):
    for place in board:
        if place["name"] in propperties:
            place["owner"] = None
    
