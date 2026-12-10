guess = None
print("Word guessing game started! I'll give a hint, you make a guess!")
print("Hint number 1! This animal lives underwater!")
print("Hint number 2! It has 8 legs!")
print("Last hint, it has multiple hearts")
def game():
  guess = input("What do you this word is?")
  if guess != "octopus":
    print("Wrong!")
    guess = input("Try again!")
    game()

  if guess == "octopus":
    print("Correct! You win!")
game()
