import random

def simple_ai_guess():
    number = random.randint(1, 10)
    attempts = 3
    
    print("Tebak angka antara 1-10. Kamu punya 3 kesempatan!")

    while attempts > 0:
        try:
            guess = int(input("Masukkan tebakanmu: "))
            
            if guess < 1 or guess > 10:
                print("Angka harus antara 1 sampai 10!")
                continue
            
            if guess == number:
                print("AI: Benar! Kamu menebak angka dengan tepat.")
                return
            else:
                attempts -= 1
                print(f"Salah! Sisa kesempatan: {attempts}")
        
        except ValueError:
            print("Input harus berupa angka!")

    print(f"AI: Game over! Angka yang benar adalah {number}.")

simple_ai_guess()