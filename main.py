from printer.user_printer import turn_printer,loser_printer,all_balances_printer,winner_printer
from game_helper.utils import restart_player,move,place_operator,get_players,get_current_player,roll_dice,remove_player,check_winner,update_board
def monopoly():
    players = get_players()
    flag = True
    print("===== Monopoly =====")
    while flag:
        current = get_current_player(players)
        turn_printer(current)
        dice = roll_dice(current)
        if not dice:
            all_balances_printer(players)
            continue
        move(current,dice)   
        if not place_operator(current):
            loser_printer(current)
            update_board(current["property"])
            remove_player(current,players)
            if check_winner(players):
                flag = False
        else:
            all_balances_printer(players)
    winner_printer(players)

monopoly()    


        




