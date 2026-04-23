import random
import json

FILNAMN = "highscore.json"


# Ladda highscore från JSON
def ladda_highscore():
    try:
        with open(FILNAMN, "r") as fil:
            highscore = json.load(fil)
    except:
        highscore = []
    return highscore


# Spara highscore till JSON
def spara_highscore(highscore):
    with open(FILNAMN, "w") as fil:
        json.dump(highscore, fil, indent=4, ensure_ascii=False)


# Spela en omgång
def spela():
    hemligt_tal = random.randint(1, 100)
    antal = 0

    print("Jag tänker på ett tal mellan 1 och 100.")

    while True:
        try:
            gissa = int(input("Gissa: "))
            antal += 1

            if gissa < hemligt_tal:
                print("För lågt!")

            elif gissa > hemligt_tal:
                print("För högt!")

            else:
                print(f"Rätt! {antal} gissningar.")
                return antal

        except:
            print("Du måste skriva ett heltal!")


# Visa highscore
def visa_highscore(highscore):

    print("\n--- HIGHSCORE ---")

    if len(highscore) == 0:
        print("Inga resultat ännu.")
        return

    # Sortera efter antal gissningar
    sorterad = sorted(
        highscore,
        key=lambda x: x["gissningar"]
    )

    plats = 1

    for spelare in sorterad:
        namn = spelare["namn"]
        gissningar = spelare["gissningar"]

        print(f"{plats}. {namn} - {gissningar} gissningar")

        plats += 1


# Huvudprogram
def huvudprogram():

    highscore = ladda_highscore()

    while True:

        print("\n--- HÖGT / LÅGT ---")
        print("1. Spela ny omgång")
        print("2. Visa highscore")
        print("3. Avsluta")

        val = input("Välj: ")

        if val == "1":

            antal = spela()

            namn = input("Skriv ditt namn: ")

            spelare = {}

            spelare["namn"] = namn
            spelare["gissningar"] = antal

            highscore.append(spelare)

            spara_highscore(highscore)

        elif val == "2":

            visa_highscore(highscore)

        elif val == "3":

            print("Programmet avslutas.")
            break

        else:

            print("Ogiltigt val!")


# Starta programmet
huvudprogram()