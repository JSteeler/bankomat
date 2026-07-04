from data import *
lets_continue = True


def menus():
    global users, user_id, user_data
    menu = int(input("1 - Zobrazit zůstatek\n2 - Vybrat hotovost\n3 - Vložit peníze\n4 - Odhlásit se "))
    if menu == 1:
        print(f"Váš zůstatek: {user_id[user_data]["cash"]} KČ.")
        menus()
    elif menu == 2:
        withdraw_c = int(input("Kolik peněz chcete vybrat? "))
        if withdraw_c > 0 and withdraw_c <= user_id[user_data]["cash"]:
            user_id[user_data]["cash"] -= withdraw_c
            print(f"Z vašeho účtu jste vybral {withdraw_c} KČ.")
        else:
            print("Nemáte dostatečný zůstatek!")
        menus()
    elif menu == 3:
        insert_c = int(input("Kolik peněz chcete vložit? "))
        if insert_c > 0:
            user_id[user_data]["cash"] += insert_c
            print(f"Vložil jste {insert_c} KČ na váš účet.")
        else:
            print("Částka nesmí být záporná!")
        menus()
    elif menu == 4:
        print("Jste odhlášen.")

def start():
    while lets_continue:
        wrong_pin = 0
        print("Vítejte v Capy Bank.")
        card_num = int(input("Zadejte číslo karty: "))
        for user_id, user_data in users.items():
            if card_num in users:
                current_user = card_num
                card_PIN = int(input("Zadejte PIN: "))
                if card_PIN != current_user["pin"]:
                    wrong_pin += 1
                    PIN_again = input("Zadaný PIN není správný! Zadejte PIN znovu: ")

                else:
                    menus()
                    break
            else:
                print("Tato karta neexistuje!")
                break



start()



