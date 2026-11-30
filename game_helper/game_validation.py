from data_base.board import board

def finish_round(player:dict,dice):
    if player["position"] + dice > len(board) -1:
        player["balance"] += 200
        return True
    return False

    
def is_tax_place(place:dict):
    return place["type"] == "tax"


def is_property(place:dict):
    return place["type"] == "property"

def his_property(player,place):
    return player["name"] == place["owner"]

def no_owner(place):
    return place["owner"] is None

def lost(res):
    return res == "end"

def can_pay(balance,price):
    return balance >= price

def is_jail(place):
    if place["name"] == "jail":
        return True
    return


