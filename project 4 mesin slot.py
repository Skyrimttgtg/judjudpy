import random

balance = 0

print("=========Slot JudJud=========")

while True:
    gambar1 = ("anggur", "nanas", "apel")
    gambar2 = ("anggur", "nanas", "apel")
    gambar3 = ("anggur", "nanas", "apel") 
    
    print("1. topup")
    print("2. play") 
    print("3. Stop playing")

    pilihan = input("masukan pilihan (1/2/3): ").strip()

    if pilihan == "1": 
        try: 
            topup = int(input("enter amount of money you want: "))
            if topup <= 0: 
                print("you can't topup below 0!")
            else: 
                balance += topup
                print(f"topup succesful, you balance is {balance}")
        except ValueError: 
            print("Enter valid bumber!")

    elif pilihan == "2": 
        try:
            if balance <= 0: 
                print(f"You balance is {balance}, topup to play again!")
                continue
            bet = int(input("Enter your bet: "))
            if bet > balance: 
                print("your balance not enough!")
                continue
            if bet <= 0: 
                print("bet cant be under 0!")
                continue
        except ValueError: 
            print("bet must be number!")
            continue
        lever = input("Ready for gamble (y/n)?: ").lower().strip() 
        if lever == "y": 
            line1 = random.choice(gambar1)
            line2 = random.choice(gambar2)
            line3 = random.choice(gambar3) 
            print(line1, line2, line3)
            if line1 == line2 == line3: 
                win = int(bet * 1.3)
                balance += win
                print(F"JACKPOTTT!!!, your balance are now {balance}")
            else: 
                lose = int(bet * 1)
                balance -= lose
                print(F"rungkad, your balance are now {balance}")
        elif lever == "n": 
            print("just tell me when you ready!!")
            continue
        else: 
            print("invalid choice!")

    elif pilihan == "3": 
        print("thankyou for playing!")
        print("=============================")
        break
print("berhenti sekarang untuk masa depan yang lebih nyaman!")