# Problem Set 2, hangman.py
# Name: Yoshithaa Sree G
# Collaborators:NIL
# Time spent:3 days
# -----------------------------------
# Hangman Game
# -----------------------------------
# Helper code

import random
import string
import os


# Fix for FileNotFoundError: ensures words.txt is loaded from the same folder as the program file
file_path = os.path.join(os.path.dirname(__file__), "words.txt")
inFile = open(file_path, 'r')


WORDLIST_FILENAME = "words.txt"


def load_words():
    """
    WHAT THIS FUNCTION DOES:
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    inFile = open(file_path, 'r')
    line = inFile.readline()
    wordlist = line.split()
    print("  ", len(wordlist), "words loaded.")
    return wordlist



def choose_word(wordlist):
    """
    WHAT THIS FUNCTION DOES:
    wordlist (list): list of words (strings)
    
    Returns a word from wordlist at random
    """
    return random.choice(wordlist)

# -----------------------------------

# Load the list of words into the variable wordlist
# so that it can be accessed from anywhere in the program
wordlist = load_words()


def is_word_guessed(secret_word, letters_guessed):
    '''
    WHAT THIS FUNCTION DOES:
    secret_word: string, the word the user is guessing; assumes all letters are
      lowercase
    letters_guessed: list (of letters), which letters have been guessed so far;
      assumes that all letters are lowercase
    returns: boolean, True if all the letters of secret_word are in letters_guessed;
      False otherwise
    '''
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True



def get_guessed_word(secret_word, letters_guessed):
    '''
    WHAT THIS FUNCTION DOES:
    secret_word: string, the word the user is guessing
    letters_guessed: list (of letters), which letters have been guessed so far
    returns: string, comprised of letters, underscores (_), and spaces that represents
      which letters in secret_word have been guessed so far.
    '''
    result=""
    for i in secret_word:
        if i in letters_guessed:
            result+=i
        else:
            result+='_ '
    return result
    


def get_available_letters(letters_guessed):
    '''
    WHAT THIS FUNCTION DOES:
    letters_guessed: list (of letters), which letters have been guessed so far
    returns: string (of letters), comprised of letters that represents which letters have not
      yet been guessed.
    '''

    yet_to_guess=""
    for i in string.ascii_lowercase: 
    #gets all the ascii letters using the string library or class
        if i not in letters_guessed:
            yet_to_guess+=i
    return yet_to_guess
    


def hangman(secret_word):
    '''
    WHAT THIS FUNCTION DOES:
    secret_word: string, the secret word to guess.
    
    Starts up an interactive game of Hangman.
    
    * At the start of the game, let the user know how many 
      letters the secret_word contains and how many guesses s/he starts with.
      
    * The user should start with 6 guesses

    * Before each round, you should display to the user how many guesses
      s/he has left and the letters that the user has not yet guessed.
    
    * Ask the user to supply one guess per round. Remember to make
      sure that the user puts in a letter!
    
    * The user should receive feedback immediately after each guess 
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the 
      partially guessed word so far.
    
    Follows the other limitations detailed in the problem write-up.
    '''

    guesses=6
    warnings = 3
    vowels = "aeiou"
    letters_guessed=[]

    print("WELCOME TO HANGMAN !!!")
    print("The word has ",len(secret_word)," letters")

    while guesses > 0:
        print("\nYou have ",guesses, " guesses left.")
        print("Available letters: ",get_available_letters(letters_guessed))
        print("-----------------------------------------")
        guess = input("Please guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            if warnings>0:
                warnings-= 1
                print("Oops! That is not a letter, You have {warnings} warnings")
                print("warnings left:",get_guessed_word(secret_word, letters_guessed))
                print("-----------------------------------------")
            else:
                guesses-= 1
                print(f"Oops! That is not a letter. You have no warnings left so you lose one guess:")
                print(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")
            continue

        if guess in letters_guessed:
            print(f"uh no, you have already guessed this letter!")
            print(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")
            continue
        else:
            letters_guessed.append(guess)

        if guess in secret_word:
            print("great guess!!")
            print(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")
        else:
            if guess in vowels:
                guesses-=2
            else:
                guesses-= 1

            print(f"oops the letter is not in my word ! ")
            print(f"you have {guesses} left !")
            print(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")

        if is_word_guessed(secret_word, letters_guessed):
            print("\ncongratulations! you have won the game !")
            print(r"\^o^/")
            score = guesses*len(set(secret_word))
            print(f"Your total score is: {score}")
            print("-------------------***-------------------")
            return
        
    print("＞︿＜")
    print("Sorry, you have run out of guesses! the secret word was: ",secret_word)



# -----------------------------------
def match_with_gaps(my_word, other_word):
    '''
    WHAT THIS FUNCTION DOES:
    my_word: string with _ characters, current guess of secret word
    other_word: string, regular English word
    returns: boolean, True if all the actual letters of my_word match the 
        corresponding letters of other_word, or the letter is the special symbol
        _ , and my_word and other_word are of the same length;
        False otherwise: 
    '''
    my_word = my_word.replace(" ", "")
    l=len(my_word)
    
    if l!=len(other_word):
        return False

    for i in range(l):
        if my_word[i]=="_":
            if other_word[i] in my_word:
                return False
        else:
            if my_word[i] != other_word[i]:
                return False
    return True



def show_possible_matches(my_word):
    '''
    WHAT THIS FUNCTION DOES:
    my_word: string with _ characters, current guess of secret word
    returns: nothing, but should print out every word in wordlist that matches my_word
             Keep in mind that in hangman when a letter is guessed, all the positions
             at which that letter occurs in the secret word are revealed.
             Therefore, the hidden letter(_ ) cannot be one of the letters in the word
             that has already been revealed.

    '''

    found = False
    
    for word in wordlist:
        if match_with_gaps(my_word, word):
            print(word,end=" ")
            found= True

    if not found:
        print("No matches found")



def hangman_with_hints(secret_word):
    '''
    WHAT THIS FUNCTION DOES:
    secret_word: string, the secret word to guess.
    
    Starts up an interactive game of Hangman.
    
    * At the start of the game, let the user know how many 
      letters the secret_word contains and how many guesses s/he starts with.
      
    * The user should start with 6 guesses
    
    * Before each round, you should display to the user how many guesses
      s/he has left and the letters that the user has not yet guessed.
    
    * Ask the user to supply one guess per round. Make sure to check that the user guesses a letter
      
    * The user should receive feedback immediately after each guess 
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the 
      partially guessed word so far.
      
    * If the guess is the symbol *, print out all words in wordlist that
      matches the current guessed word. 
    
    Follows the other limitations detailed in the problem write-up.
    '''

    guesses=6
    warnings = 3
    vowels = "aeiou"
    letters_guessed=[]

    print("WELCOME TO HANGMAN !!!")
    print("The word has ",len(secret_word)," letters")

    while guesses > 0:
        print("\nYou have ",guesses, " guesses left.")
        print("Available letters: ",get_available_letters(letters_guessed))
        print("-----------------------------------------")
        guess = input("Please guess a letter: ").lower()
        
        if guess == "*":
            show_possible_matches(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")
            continue 

        if not guess.isalpha() or len(guess) != 1:
            if warnings>0:
                warnings-= 1
                print(f"Oops! That is not a letter, You have {warnings} warnings")
                print("warnings left:",get_guessed_word(secret_word, letters_guessed))
                print("-----------------------------------------")
            else:
                guesses-= 1
                print(f"Oops! That is not a letter. You have no warnings left so you lose one guess:")
                print(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")
            continue

        if guess in letters_guessed:
            print(f"uh no, you have already guessed this letter!")
            print(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")
            continue
        else:
            letters_guessed.append(guess)

        if guess in secret_word:
            print(f"great guess!!")
            print(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")
        else:
            if guess in vowels:
                guesses-=2
            else:
                guesses-= 1

            print("oops the letter is not in my word ! ")
            print(f"you have {guesses} left !")
            print(get_guessed_word(secret_word, letters_guessed))
            print("-----------------------------------------")

        if is_word_guessed(secret_word, letters_guessed):
            print(f"\ncongratulations! you have won the game !")
            score = guesses*len(set(secret_word))
            print(f"Your total score is: {score}")
            print(r"\^o^/")
            print("-------------------***-------------------")
            return
        
    print("＞︿＜")
    print("Sorry, you have run out of guesses! the secret word was: ",secret_word)
    print("-----------------------------------------------------------------------")



if __name__ == "__main__":

    # To test part 2, comment out the pass line above and
    # uncomment the following two lines.
    
    #secret_word = choose_word(wordlist)
    #hangman(secret_word)
    
    # To test part 3 re-comment out the above lines and 
    # uncomment the following two lines. 
    
    secret_word = choose_word(wordlist)
    hangman_with_hints(secret_word)
