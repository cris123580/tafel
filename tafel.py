import random

def tafel_quiz():
    score = 0
    for i in range(10):  # 10 vragen
        getal = random.randint(1, 12)
        factor = random.randint(1, 12)
        juist_antwoord = getal * factor

        print(f"Wat is {getal} × {factor}?")
        try:
            antwoord = int(input("Jouw antwoord: "))
            if antwoord == juist_antwoord:
                print("✅ Goed gedaan!")
                score += 1
            else:
                print(f"❌ Oeps! Het juiste antwoord is {juist_antwoord}.")
        except ValueError:
            print("⚠️ Ongeldig invoer. Probeer een getal in te voeren.")

    print(f"\nJe eindscore is: {score} van de 10")

tafel_quiz()