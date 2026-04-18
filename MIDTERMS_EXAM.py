class_section = ""
coordinator = ""

# INPUT: Class Section (validation)
while True:
    class_section = input("Class section: ")

    if class_section == "" or class_section.replace(" ", "") == "":
        print("Invalid input. Class section cannot be blank. Try again.")
    else:
        break

# INPUT: Coordinator Name (validation)
while True:
    coordinator = input("Coordinator name: ")

    if coordinator == "" or coordinator.replace(" ", "") == "":
        print("Invalid input. Coordinator name cannot be blank. Try again.")
    else:
        break


print("\n==========================================")
print("   INTRAMURALS -- SPORTS EVENTS")
print("==========================================")
print(" 1. Basketball    [Team]")
print(" 2. Volleyball    [Team]")
print(" 3. Badminton     [Individual]")
print(" 4. Chess         [Individual]")
print(" 5. Table Tennis  [Individual]")
print("==========================================")

total_points = 0
game = 1

sports = ["", "Basketball", "Volleyball", "Badminton", "Chess", "Table Tennis"]

while game <= 4:

    print("\n--- GAME", game, "---")

    # SPORT INPUT
    sport = input("Sport number (0 to skip): ")

    if sport == "0":
        game = game + 1
        continue

    if sport != "1" and sport != "2" and sport != "3" and sport != "4" and sport != "5":
        print("Invalid sport selection. Try again.")
        continue

    # OPPOSING TEAM
    opposing = input("Opposing section: ")

    if opposing == "" or opposing.replace(" ", "") == "":
        print("Invalid input. Opposing section cannot be blank. Try again.")
        continue

    # RESULT INPUT
    result = input("Result (W/L): ")

    if result != "W" and result != "L":
        print("Invalid input. Only W or L allowed. Try again.")
        continue

    # POINT COMPUTATION
    points = 0
    if result == "W":
        points = 3
    else:
        points = 0

    total_points = total_points + points

    print("Recorded:", sports[int(sport)], "| vs", opposing, "| Points:", points)

    game = game + 1


# RANKING
standing = ""

if total_points >= 9:
    standing = "GOLD CONTENDER"
elif total_points >= 6:
    standing = "SILVER PUSH"
else:
    standing = "KEEP FIGHTING"


print("\n=============================================")
print("    " + class_section + " -- GAME RESULTS BOARD")
print("=============================================")
print("Coordinator :", coordinator)
print("---------------------------------------------")
print("Total Points   :", total_points)
print("Standing       :", standing)
print("=============================================")
