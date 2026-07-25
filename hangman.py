import random

stages = [
    """
      +---+

      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+

      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+

      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+

      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
]

word_list = ["abhinav", "buffoon", "television", "meeting", "program"]
chosenword = random.choice(word_list)


placeholder = ""
word_length = len(chosenword)  # number of letters in the word chosen by computer
for position in range(word_length):
    placeholder += "_"  # adds a underscore for each letter in the word
print(placeholder)

game_over = False
correct_letters = []


lives = 3 

while not game_over:  # while not game over
    userchoice = input("What is your chosen letter: ").lower()
    display = ""
    correct_letters.append(userchoice)  # saves the letter so it dosent disappear after turn 1
    
    for letter in chosenword:
        if letter == userchoice:
            display += letter  # adds the correct guessed letter to the display
        elif letter in correct_letters:  # Checks if you guessed it on a previous turn
            display += letter  # keeps the old correct letters on the screen
        else:
            display += "_"
            
    print(display)
    
    if userchoice not in chosenword:
        lives -= 1
        print(f"Wrong answer, You have {lives} lives left.")
        if lives < 0:  
            game_over = True
            print("*********** GAME OVER ***********")
            
    if "_" not in display:
        game_over = True
        print("*********** YOU WIN ***********")
    if not game_over:
        print(stages[lives])

