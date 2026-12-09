import random
word_list = ["python", "java", "kotlin", "javascript"]
print("Welcome to Hangman!")
chosen_word = random.choice(word_list)
print("The word has", len(chosen_word), "letters.")
print("You have 6 attempts to guess the word.")
print("Let's begin!")