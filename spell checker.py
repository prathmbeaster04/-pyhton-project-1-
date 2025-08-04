 # Step 1: Importing required library
from spellchecker import SpellChecker  # It detects and corrects spelling

# Step 2: Creating the app class
class SpellCheckerApp:
    def __init__(self):  # Constructor starts by default after object is created
        self.spell = SpellChecker()  # Object to check spelling

    # Step 3: Defining the function
    def correct_text(self, text):  # Function
        words = text.split()  # Splitting the words
        corrected_words = []  # To save the corrected words

        for word in words:  # For loop
            corrected_word = self.spell.correction(word)  # Spelling correction
            if corrected_word != word.lower():  # Check if correction is needed
                print(f'Correcting "{word}" to "{corrected_word}"')  # Feedback
            corrected_words.append(corrected_word)  # Append corrected or original word

        # Step 4: Returning the corrected sentence
        return ' '.join(corrected_words)  # Join with space

    # Step 5: Creating function to take user input
    def run(self):
        print("\nSpell Checker")
        while True:
            text = input("Enter text to check (or type 'exit' to quit): ")
            if text.lower() == "exit":
                print("Closing the program.")
                break
            corrected_text = self.correct_text(text)
            print(f'Corrected text: {corrected_text}')  # Print corrected text

# Step 6: Running the program
if __name__ == "__main__":
    SpellCheckerApp().run()

                               