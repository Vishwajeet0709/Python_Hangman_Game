import random
import hangman_Stages
import word_file

lives = 6

print("Welcome to the Hangman Game")
print("You have 6 chances to guess the word")
choice = random.choice(word_file.words).lower()
display = []
for letter in choice:
    display.append("_")
print(display)
game_over = False
while not game_over:
    print("\nCurrent word:", " ".join(display))
    print("Lives left:", lives)
    guessed_letter = input("Guess the letter: ").lower()
    for position in range(len(choice)):
        letter = choice[position]
        if letter == guessed_letter:
            display[position] = guessed_letter
    print(position)
    
    if guessed_letter not in choice:
        lives -=1
        print("You lost")

        if lives == 0:
            game_over = True
            print("\nYou lost")
            print("The word was:", choice)

    if "_" not in display:
        game_over = True
        print("\nCongratulations! You Win!")
        print("The word was:", choice)
    print(hangman_Stages.stages[lives])
    

    


    