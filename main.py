# Zadané texty pro analýzu

TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to thos
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

# Databaze uživatelů pomocí slovníku
users = [
    {"user": "bob", "password": "123"},
    {"user": "ann", "password": "pass123"},
    {"user": "mike", "password": "password123"},
    {"user": "liz", "password": "pass123"}
]

special_characters = ".,;:!?()[]'\"+-*=%/"        # Speciální znaky

entered_name = input("username: ")      # Zadání jména uživatele
entered_password = input("password: ")  # Zadání hesla uivatele
print("-" * 50)


# Ověření uživatele
authenticated = False

for user in users:

    if user["user"] == entered_name and user["password"] == entered_password:
        authenticated = True
        break
  
if not authenticated:
    print("unregistered user, terminating the program..")
    print("-" * 50)
    exit()

print(f"Welcome to the app, {entered_name}\nWe have 3 texts to be analyzed.")
print("-" * 50)


text_number = int(input("Enter a number btw. 1 and 3 to select: "))     # Výběr textu k analýze


if text_number not in [1, 2, 3]:                # Ošetření, pokud uživatel nezadá číslo v rozahu 1-3
    print("incorrect value, terminating the program..")
    exit()


analyzed_text = TEXTS[text_number - 1]          # Pomocná proměnná pro analýzu textu
print("-" * 50)


capitalized_words = []                      # Pomocný list slov začínajících velkým písmenem
capital_letters_words = []                  # Pomocný list slov psaných velkými písmeny
lower_letters_words = []                    # Pomocný list slov psaných malými písmeny
numbers = []                                # Pomocný list čísel obsažených v textu


words = analyzed_text.split()               # Příprava textu pro analýzu


word_count = len(words)                      # Počet slov analyzovaného textu


for word in words:

    cleaned_word = word.strip(special_characters)
    
    if len(cleaned_word) == 1 and cleaned_word.isupper():       # Jednopísmenná slova psaná velkými písmeny (např. "I")
        capitalized_words.append(cleaned_word)
    
    elif cleaned_word and cleaned_word[0].isupper() and cleaned_word[1:].islower():      # Slova začínající velkým písmenem
        capitalized_words.append(cleaned_word)

    elif cleaned_word.isupper():                          # Slova psaná velkými písmeny
        capital_letters_words.append(cleaned_word)

    elif cleaned_word.islower():                          # Slova psaná malými písmeny
        lower_letters_words.append(cleaned_word)

    elif cleaned_word.isdigit():                          # Čísla v textu         
        numbers.append(cleaned_word) 


first_capital_letter_count = len(capitalized_words)     # Počet slov začínajících velkým písmenem
all_capital_letters_count = len(capital_letters_words)  # Počet slov psaných velkými písmeny
all_lower_letters_count = len(lower_letters_words)      # Počet slov psaných malými písmeny
number_count = len(numbers)                             # Počet čísel


numbers_int = []            # Pomocná proměnná pro převod čísel na int
for number in numbers:
    number = int(number)
    numbers_int.append(number)


all_numbers_sum = sum(numbers_int)          # Součet všech čísel v textu


print(f"There are {word_count} words in the selected text.")
print(f"There are {first_capital_letter_count} titlecase words.")
print(f"There are {all_capital_letters_count} uppercase words.")
print(f"There are {all_lower_letters_count} lowercase words.")
print(f"There are {number_count} numeric strings.")
print(f"The sum of all the numbers {all_numbers_sum}.")
print("-" * 50) 


words_length = []       # Pomocný list pro délky slov
frequency = {}          # Pomocný slovník, kolikrát se nachází slovo s daným počtem znaků v textu


for word in words:      # Získání délek slov v četně seřaznení o nejmenšího
    words_length.append(len(word.strip(special_characters)))


words_length.sort()     # Seřazení délek slov


for number in words_length:     # Získání četností slov o dané délce
 
    if number in frequency:
        frequency[number] += 1
    else:
        frequency[number] = 1


# Vtvoření grafu
print("LEN" + "|" + (10 * " ") + "OCCURRENCES" + (10 * " ") + "|" + "NR.")
print("-" * 50) 

for key, value in frequency.items():
    print(f"{' ' * (3 - len(str(key)))}{key}|{'*' * value}{' ' * (31 - (value))}|{value}")

print("-" * 50)
