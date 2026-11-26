
# ===== DATA: Nested Dictionary =====

# Doraemon Characters
doraemon = ["Robot cat from the future", "Helpful, kind, intelligent, caring"]
nobita = ["Doraemon's human friend", "Lazy, kind-hearted, emotional, irresponsible"]
shizuka = ["Nobita's friend", "Gentle, smart, friendly, helpful"]
gian = ["Nobita's classmate", "Strong, brave, sometimes a bully"]
suneo = ["Nobita's rich friend", "Rich, boastful, clever, selfish"]

# Mr. Bean Characters
mr_bean = ["Comedy character", "Funny, childish, creative, clumsy, selfish"]
teddy = ["Mr. Bean's stuffed toy", "Loyal companion"]
irma = ["Mr. Bean's friend", "Caring, patient, understanding"]

# Upin and Ipin Characters
upin = ["Elder twin brother", "Responsible, friendly, cheerful, caring"]
ipin = ["Younger twin brother", "Playful, funny, energetic, lovable"]
kak_ros = ["Older sister of Upin and Ipin", "Strict, protective"]
opah = ["Grandmother of Upin and Ipin", "Wise, patient, kind, caring"]
ehsan = ["Upin and Ipin's friend", "Confident, funny, boastful"]
mail = ["Upin and Ipin's friend", "Hardworking, practical, business-minded"]
fizi = ["Upin and Ipin's friend", "Talkative, playful, teasing"]


# Level 3: Characters
robot_cat = {"Doraemon": doraemon, "Nobita": nobita, "Shizuka": shizuka, "Gian": gian, "Suneo": suneo}
comedy = {"Mr. Bean": mr_bean, "Teddy": teddy, "Irma": irma}
two_brothers = {"Upin": upin, "Ipin": ipin, "Kak Ros": kak_ros, "Opah": opah, "Ehsan": ehsan, "Mail": mail, "Fizi": fizi}


# Level 2: Anime Titles
animation = {"Doraemon": robot_cat}
comedy_category = {"Mr. Bean": comedy}
family = {"Upin and Ipin": two_brothers}


# Level 1: Categories
anime = {"Robot Cat": animation, "Comedy Character": comedy_category, "Two Brothers": family}


# ===== FUNCTIONS: Each one does ONE job =====

def choose(dictionary, label, allow_new=False):
    """Show the keys as a numbered menu and return the one the user picks."""
    options = []
    for key in dictionary:
        options.append(key)
    if allow_new:
        print("  0 - (new " + label + ")")
    for i in range(len(options)):
        print(" ", i + 1, "-", options[i])
    while True:
        try:
            number = int(input("Enter the " + label + " number: "))
        except ValueError:
            print("Numbers only.")
            continue
        if allow_new and number == 0:
            new_key = input("Name of the new " + label + ": ")
            dictionary[new_key] = {}
            return new_key
        if number >= 1 and number <= len(options):
            return options[number - 1]
        print("No such number. Try again.")

def show_character(name, info):
    """Print one character's name, description and characteristics."""
    print("    " + name)
    print("      Description:", info[0])
    print("      Characteristics:", info[1])

def visit_anime():
    """Let the user pick a category, anime, and character."""
    print("Which category?")
    category = choose(anime, "category")
    print("Which anime in", category + "?")
    title = choose(anime[category], "anime")

    characters = anime[category][title]
    print("Welcome to", title, "- characters here:")
    for name in characters:
        print("  *", name)
    print("Who do you want to meet?")
    name = choose(characters, "character")
    show_character(name, characters[name])

def show_all():
    """Print every category, anime title and character."""
    for category, titles in anime.items():
        print(category)
        for title, characters in titles.items():
            print("  " + title)
            for name, info in characters.items():
                show_character(name, info)

def count_characters():
    """Return how many characters there are in total."""
    count = 0
    for titles in anime.values():
        for characters in titles.values():
            count = count + len(characters)
    return count

def search_character(search):
    """Print where a character is from, or 'not found'."""
    found = False
    for category, titles in anime.items():
        for title, characters in titles.items():
            if search in characters:
                print(search, "is from", title, "(" + category + ")")
                show_character(search, characters[search])
                found = True
    if found == False:
        print(search, "not found.")

def add_character():
    """Ask where the character belongs, then save it."""
    print("Where does the character belong?")
    category = choose(anime, "category", allow_new=True)
    print("Which anime in", category + "?")
    title = choose(anime[category], "anime", allow_new=True)

    name = input("Character name: ")
    description = input("Description: ")
    characteristics = input("Characteristics: ")

    anime[category][title][name] = [description, characteristics]
    print(name, "was saved in", category, ">", title)


# ===== MAIN PROGRAM: The while loop calls the functions =====

while True:
    print()
    print("===== ANIME DATABASE =====")
    print("1. Visit an anime")
    print("2. Show everything")
    print("3. Search a character")
    print("4. Add a character")
    print("5. Count characters")
    print("6. Exit")

    choice = input("Choice: ")
    if choice == "1":
        visit_anime()
    elif choice == "2":
        show_all()
    elif choice == "3":
        name = input("Character name: ")
        search_character(name)
    elif choice == "4":
        add_character()
    elif choice == "5":
        print("Total characters:", count_characters())
    elif choice == "6":
        print("Sayonara!")
        break
    else:
        print("Invalid choice. Enter 1 to 6.")
