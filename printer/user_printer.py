
def balance_printer(player):
    print("your balance is: ",player["balance"])
    
def turn_printer(player):
    print(f"{player["name"]} turn | balance: {player["balance"]}")
    
def loser_printer(player):
    print(player["name"],"lost the game")

def all_balances_printer(players):
    print("balances: ",end ="")
    for player in players:
        print(f"{player["name"]} {player["balance"]}NIS |",end = " ")
    print()
    print("---------------")
    return

def winner_printer(players):
    print(f"{players[0]["name"]} is the winner !!!")