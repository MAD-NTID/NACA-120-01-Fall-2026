import re

# Predefined variables
games_records = [] #this will keep a list of all game sales


# Predefined function
def display_menu():
    print("Menu Options:")
    print("1. Create a new sale")
    print("2. Remove a record")
    print("3. Show all sales")
    print("4. Filter sale by platform")
    print("5. Exit")


# Predefined function
def menu_selection():
    display_menu()
    while True:
        try:
            choice = int(input("Enter your choice (1-5): "))
            if choice < 1 or choice > 5:
                print("Invalid choice. Please enter a number between 1 and 5.")
                continue

            return choice

        except ValueError:
            print("Invalid input. Please enter a valid number.")


# Functions to be completed by the student


def is_valid_date(date):
    # (0[1-9]|1[0-2])\-[0-3][0-9]\-[1-2][[0-9]{3}
    # ^\d{2}-\d{2}-\d{4}$
    pattern = r'^\d{2}-\d{2}-\d{4}$'

    return bool(re.match(pattern, date))


def create_sale():
    name = input("Enter the name of the game: ")
    platform = input("Enter the Platform for the game: ")

    while True:
        date = input("Enter the Date of Purchase as MM-DD-YYYY: ")

        if is_valid_date(date):
            break
        else:
            print("Invalid Date of Purchase")

    cost = float(input("Enter the Cost of the Game: "))

    # name, platform, date, cost
    game = {
        "name": name,
        "platform": platform,
        "date": date,
        "cost": cost
    }

    games_records.append(game)

    print("Game record added")


def remove_record():
    name = input("Enter the name of the game to remove: ").lower()
    platform = input("Enter the platform of the game to remove: ").lower()
    game_removed = None

    for i in range(len(games_records)):
        game = games_records[i]

        if game['name'].lower() == name and game['platform'].lower() == platform:
            game_removed = games_records.pop(i)
            print("Record removed successfully.")
            break

    if game_removed is None:
        print(f"Game {name} for {platform} could not be found")



def show_sales():
    if len(games_records) == 0:
        print("The list is currently empty.")

    for game in games_records:
        print(game)
    


def filter_by_platform_rec(record_list, target, filtered_list):
    # what is the base case
    if len(record_list) == 0:
        # return # this works too, but next one is more clear
        return filtered_list

    if record_list[0]['platform'].lower() == target.lower():
        filtered_list.append(record_list[0])

    record_list = record_list[1:]

    filter_by_platform_rec(record_list, target, filtered_list)
    


def filter_by_platform():
    platform = input("Enter the platform to filterd games: ").lower()

    filtered_by_platform = []

    filter_by_platform_rec(games_records, platform, filtered_by_platform)

    print(filtered_by_platform)


def main():
    while True:
        try:
            selection = menu_selection()
    
            if selection == 1:
                create_sale()
            elif selection == 2:
                remove_record()
            elif selection == 3:
                show_sales()
            elif selection == 4:
                filter_by_platform()
            else:
                print("Thank you for using our program")
                break
                
        except:
            print("Invalid action!")


if __name__ == "__main__":
    main()
