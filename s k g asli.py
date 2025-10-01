import random

def get_computer_choice():
    choices = ['s', 'k', 'g']  
    return random.choice(choices)

def moghaiese(user, computer):
    if user == computer:
        return "mosavi"
    elif (user == 's' and computer == 'g') or (user == 'k' and computer == 's') or (user == 'g' and computer == 'k'):
        return "user barande shod"
    else:
        return "computer barande shod"

def play_game():
    computer_score = 0
    user_score = 0
    print("--------------------------")
    print("Be bazi s, k, g khosh amadid")
    print("s = sang, k = kaghaz, g = gheychi")
    print("Type kon 'exit' baraye khoroj az bazi")
    print("--------------------------")

    while True:#اين حلقه رو بي وقفه ادامه ميده
        user_select = input("Entekhab konid (s/k/g): ").lower()

        if user_select == "exit":
            break

        if user_select not in ['s', 'k', 'g']:
            print("Voroodi na motabar ast.")
            continue

        computer_select = get_computer_choice()
        print("Entekhab computer:", computer_select)

        result = moghaiese(user_select, computer_select)
        print("Natije:", result)

        if result == "user barande shod":
            user_score += 1
        elif result == "computer barande shod":
            computer_score += 1
        else :
            
            computer_score==user_score

        print(f"Emtiaz shoma: {user_score} , Emtiaz computer: {computer_score}")#f=f_stingکه به پايتون اجازه ميده متغير رو مستقيم تومتن بزاريم{مقدار متغير توش چاپ ميش}
        print("-------------------------------------")


play_game()
