# COS 101 Dictionary Assignment
# Translates the 20 English words into the language the user selects.

# Dictionary: each language has 20 English words and their translations
translations = {
    "hausa": {
        "water": "ruwa",
        "food": "abinci",
        "house": "gida",
        "person": "mutum",
        "child": "yaro",
        "mother": "uwa",
        "father": "uba",
        "money": "kudi",
        "market": "kasuwa",
        "road": "hanya",
        "sun": "rana",
        "moon": "wata",
        "fire": "wuta",
        "book": "littafi",
        "friend": "aboki",
        "work": "aiki",
        "sleep": "barci",
        "love": "so",
        "peace": "zaman lafiya",
        "thank you": "na gode"
    },
    "yoruba": {
        "water": "omi",
        "food": "ounje",
        "house": "ile",
        "person": "eniyan",
        "child": "omo",
        "mother": "iya",
        "father": "baba",
        "money": "owo",
        "market": "oja",
        "road": "ona",
        "sun": "oorun",
        "moon": "osupa",
        "fire": "ina",
        "book": "iwe",
        "friend": "ore",
        "work": "ise",
        "sleep": "orun",
        "love": "ife",
        "peace": "alaafia",
        "thank you": "e se"
    },
    "igbo": {
        "water": "mmiri",
        "food": "nri",
        "house": "ulo",
        "person": "mmadu",
        "child": "nwa",
        "mother": "nne",
        "father": "nna",
        "money": "ego",
        "market": "ahia",
        "road": "uzo",
        "sun": "anyanwu",
        "moon": "onwa",
        "fire": "oku",
        "book": "akwukwo",
        "friend": "enyi",
        "work": "oru",
        "sleep": "ura",
        "love": "ihunanya",
        "peace": "udo",
        "thank you": "daalu"
    },
    "tiv": {
        "water": "mnger",
        "food": "kwaghyan",
        "house": "ya",
        "person": "or",
        "child": "wan",
        "mother": "ngou",
        "father": "ter",
        "money": "inyaregh",
        "market": "kasua",
        "road": "gbenda",
        "sun": "iyange",
        "moon": "uwer",
        "fire": "usu",
        "book": "takerada",
        "friend": "hur-or",
        "work": "tom",
        "sleep": "mnyam",
        "love": "dooshima",
        "peace": "bem",
        "thank you": "m sugh u"
    },
    "ibie": {
        "water": "Amhe",
        "food": "Ami nale",
        "house": "Owa",
        "person": "Ogbo",
        "child": "Omo",
        "mother": "Eyoh",
        "father": "Eta",
        "money": "Ukpagho",
        "market": "Oki",
        "road": "Ode",
        "sun": "Ovho",
        "moon": "uki",
        "fire": "Ereh",
        "book": "Ebeh",
        "friend": "Ukpokia",
        "work": "Ukayia",
        "sleep": "Owese",
        "love": "ogweme",
        "peace": "ofome",
        "thank you": "Umakhale"
    }
}


# The language names, in the order they appear in the menu
languages = ["hausa", "yoruba", "igbo", "tiv", "ibie"]


def show_menu():
    """Print the list of languages the user can choose from."""
    print("Select a language to translate into:")
    for number, name in enumerate(languages, start=1):
        print(f"  {number}. {name.capitalize()}")



def get_choice():
    """Ask for a choice (number or name). Return the language name, or None if invalid."""
    answer = input("Enter your choice (1-5 or the language name): ").strip().lower()

    if answer in languages:
        return answer
    if answer.isdigit() and 1 <= int(answer) <= len(languages):
        return languages[int(answer) - 1]
    return None


def translate_all(language):
    """Load the chosen dictionary and print all 20 words with their translations."""
    chosen_dictionary = translations[language]
    print(f"\nEnglish -> {language.capitalize()}")
    print("-" * 30)
    for english_word, translated_word in chosen_dictionary.items():
        print(f"{english_word:<12} -> {translated_word}")


def main():
    show_menu()
    language = get_choice()

    # Keep asking until the choice is valid
    while language is None:
        print("Invalid entry. Please choose a number from 1 to 5 or type a language from the list.\n")
        show_menu()
        language = get_choice()

    translate_all(language)


main()