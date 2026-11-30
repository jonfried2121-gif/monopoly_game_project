

def get_name():
    flag = True
    while flag:
        name = input("enter player name until yot enter none: ")
        if name == "":
            print("name cant be empty")
            continue
        else:
            flag = False     
    return name

def get_answer(name,price):
    flag = True
    while flag:
        ans = input(f"do you want to buy {name} for {price} shekel (y/n): ")
        if ans.lower() not in{"y","n"}:
            continue
        flag = False
    return ans