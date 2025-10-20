# Wordle Terminal Game: Jamie Cox 02/10/25

import random

attempts = 6   # No. of turns per game
correctLetters = 0  # No. of correct letters guessed
score = 0   # No. of games won in session
words = [] # List of accepted guesses
answers = [] # List of possible answers
incorrectLetters = [] # List of guessed letters not in the word
dailyWord = ""   # dailyWord answer
guess = ""  # User's word guess
yesList = ["Yes", "Y", "y", "yes", "YES"]
noList = ["No", "N", "n", "NO", "no"]  # Lists defining proper inputs for y/n requests

def checkWords(guess, dailyWord):
    correctLetters = 0
    incorrectLetters = []
    for i in range(0, 5):
        if dailyWord[i] == guess[i]:
            print(guess[i] + " is in the correct place")
            correctLetters += 1
        elif guess[i] in dailyWord:
            print(guess[i] + " is in the word, but the wrong place")
        else:
            print(guess[i] + " is not in the word")
            incorrectLetters.append(guess[i])
    return correctLetters, incorrectLetters
# Iterates over each letter, checks if the letter is in the correct place, will increment a counter if true
# then checks if its in the same position or not in the word, and prints the result
# Returns the number of correct letters and array of incorrect letters 

def replay(answers):
    replay = input("Replay? y/n: ")
    while (replay not in yesList) and (replay not in noList):
        replay = input("Replay? y/n: ")
        # Ensure user can only respond with a valid y or n statement
    if replay in yesList:
        print("Selecting new word...")
        newWord = chooseWord(answers)
        replayChoice = True
        return replayChoice, newWord
        # Selects a new word for next round, and returns it along with the choice
    else:
        replayChoice = False
        return replayChoice, "empty"
        # If replay isnt chosen returns the choice and a filler new word

def chooseWord(answers):
    dailyWord = ""
    x = random.randint(0, len(answers) - 1)
    dailyWord = answers[x]
    return dailyWord
    # Selects and returns random word from answers list

print("Welcome to wordle, guess the correct 5 letter word in 6 turns to win!")
print("Letters are either not in the word, in the word but the wrong space, or in the word and correct space")
print("Once all the correct letters are guessed the game is won!")

with open("words.txt", "r") as wordlist:
    for line in wordlist:
        words.append(line.strip())

with open("answers.txt", "r") as answerlist:
    for line in answerlist:
        answers.append(line.strip())
        
dailyWord = chooseWord(answers)
#Uses function to choose random word from the answers lists as the daily word


# Opens words and answers txt.file to create list of accepted guesses, and answers 

dailyWord = chooseWord(answers)
# Chooses a random word as the answer before starting the game

while attempts > -1:    
    if attempts == 0:
        print("You Lose :( , the correct word was: " + dailyWord)
        print("Current Score: " + str(score))
        # Ends the game after 6 attempts, and prints loss statement
    
        choice, newWord = replay(answers)
        if choice == True:
            attempts = 6
            dailyWord = newWord
            incorrectLetters = []
        else:
            attempts = -2
        # Allows user to restart after game end, if user chooses y, chooses new word and resets attempts
            
    if attempts > 0:
        guess = input("Enter a 5 letter word: ")
        guess = guess.strip()
        guess = guess.lower()
        # Ensure input is always lowercase with no spaces to match wordlist
        while (len(guess) != 5) or (guess.isalpha() != True) or (guess not in words):
            print("Please enter a valid word")
            guess = input("Enter a 5 letter word: ")
        # Continues only if guess is 5 letters, only contains letters and is in the words list
            
        correctLetters, incorrectLetters_guess = checkWords(guess, dailyWord)
        incorrectLetters = list(set(incorrectLetters + incorrectLetters_guess))
        #Calls the check word functions and get the number of correct letters
        #Creates a list of incorrect letters by combining the current list with the list returned by the function
        
        if correctLetters == 5:
            print("You Win!, the correct word was: " + dailyWord)
            score += 1
            print("Current Score: " + str(score))
            #If the users has guessed all letter correctly the game is won
            # Print win statement and increments score by 1 
            
            choice, newWord = replay(answers)
            if choice == True:
                attempts = 6
                dailyWord = newWord
                incorrectLetters = []
            else:
                attempts = -2
            #Gives user option to replay, and resets game varibles if accepted, else will set attempts to -2 to end the main game loop
                
        else:
            attempts = attempts - 1
        if attempts > 0:
            print("Remaining attempts: " + str(attempts))
            print("Incorrect Letters: ", incorrectLetters)
        # Reduces the number of attempts by 1 each turn








