import tkinter as tk
from tkinter import ttk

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

# Create the main application window
root = tk.Tk()

# Give the window a title
root.title("NAIJA TRANSLATION")

# Set the window size
root.geometry("400x400")
# Create a label that says "Select language"
language_label = tk.Label(root, text="Select language")
language_label.pack(pady=10)
# Create a dropdown menu to choose a language
language_dropdown = ttk.Combobox(root, values=["Hausa", "Yoruba", "Igbo", "Tiv", "Ibie"], state="readonly")
language_dropdown.pack(pady=5)
# Create a label that says "Enter word"
word_label = tk.Label(root, text="Enter word")
word_label.pack(pady=10)
# Create a box where the user types a word
word_entry = tk.Entry(root, width=30)
word_entry.pack(pady=5)

# Create the Translate button (it does nothing yet)
translate_button = tk.Button(root, text="Translate")
translate_button.pack(pady=10)

# Create a label that says "Translate word"
translate_label = tk.Label(root, text="Translate word")
translate_label.pack(pady=10)

# Create a label where the translated word will appear
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=5)

# Function that runs when the Translate button is clicked
def translate_word():
    language = language_dropdown.get().lower()
    word = word_entry.get().lower().strip()

    if language == "":
        result_label.config(text="Please select a language")
    elif word in translations[language]:
        result_label.config(text=translations[language][word])
    else:
        result_label.config(text="Word not found")

# Connect the button to the function
translate_button.config(command=translate_word)

# Keep the window open
root.mainloop()


