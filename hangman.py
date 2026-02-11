import os
import random
from words import words
from hangman_lives import HANGMAN_PICS
import string

class Hangman:
    def __init__(self,word_list):
        self.word_list=word_list
        self.word=self.get_word()
        self.word_letters=set(self.word)
        self.alphabet=set(string.ascii_uppercase)
        self.guessed_letters=set()
        self.lives=6

    def get_word(self):
        word=random.choice(self.word_list)
        while '-' in word or ' ' in word:
            word=random.choice(self.word_list)
        return word.upper()
        
    def display_status(self):
        print('\n\nYou have',self.lives,'lives left')
        print("Guessed letters:", " ".join(sorted((self.guessed_letters))))
        word_list=[letter if letter in self.guessed_letters else '_' for letter in self.word]
        print('Current word: ',' '.join(word_list))
        print(HANGMAN_PICS[6-self.lives])

    def guess_letter(self,user_letter):
        if user_letter in self.alphabet-self.guessed_letters:
            self.guessed_letters.add(user_letter)
            if user_letter in self.word_letters:
                self.word_letters.remove(user_letter)
                print('Correct!!')
            else:
                print('Wrong! That letter is not in the word.')
                self.lives-=1
        elif user_letter in self.guessed_letters:
            print('You have already guessed that letter! Please try again.')
        else:
            print('Invalid character. Please try again.')
        
    def play(self):
        print('Welcome to Hangman!')
        while(len(self.word_letters)>0 and self.lives>0):
            os.system('cls' if os.name == 'nt' else 'clear')
            self.display_status()
            user_letter=input('Guess a letter: ').upper()
            self.guess_letter(user_letter)

        if(self.lives==0):
            self.display_status()  
            print('Sorry, you lost! The word was', self.word)    
        else:
            print('Congratulations! You guessed the word', self.word, 'correctly!')

score=0 

while True:
    game=Hangman(words)
    game.play()

    if game.lives > 0:
        score += 10

    print("Overall Score:", score)
    
    again = input("Play again? (y/n): ").lower()
    if again != 'y':
        break
