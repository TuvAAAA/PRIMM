import random

attacker = ["Slag", "Spark", "Eldklot", "Heal"]
skador = [5, 10, 20, 10]

hp_spelare = 100
hp_monster = 100

print("--- FIGHT START ---")

while hp_spelare > 0 and hp_monster > 0:
    val = random.choice([0, 1, 2, 3])
    
    skada = skador[val]
    if val < 3:
        hp_monster -= skada
        print(f"Du använder {attacker[val]}! Monstern tar {skada} skada.")

    else:

        print(f"Du använder {attacker[val]}! DU healar med {skada}.")
        hp_spelare += 10

    if hp_monster > 0:
        hp_spelare -= 15
        print(f"Monstret biter dig! Du tar 15 skada.")
    
    print(f"Din HP: {hp_spelare} | Monster HP: {hp_monster}\n")

if hp_spelare > 0:
    print("Du vann!")
else:
    print("Du dog...")