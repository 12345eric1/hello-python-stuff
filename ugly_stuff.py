import time
import random
guess=None

while True:
  difficulty=input("Hello loser, pick a difficulty, I hope you lose. Easy, Hard, Impossible")
  difficulty = difficulty.lower()
  if difficulty == "easy":
    secret = random.randint(1,10)
    break
  elif difficulty == "hard":
    secret = random.randint(1,500)
    break
  elif difficulty == "impossible":
    secret = random.randint(1,5000)
    break
  elif difficulty == "...":
    secret = random.randint(5000000,1000000000000000000000000)
  else:
    print("Bye bye idk")

print("I hate you pls leave")
print("Please dont wait")
time.sleep(random.randint(1,3))
print("You know it loaded nothing you dumbo you fell for the trick loser")
def game(difficulty):
  guess = int(input("Guess a number you waste of oxygen and space. "))
  if guess > secret:
    print("YOU ARE AN ACTUAL DONUT GUESS LOWER YOU LOSER")
    game(difficulty)
  if guess < secret:
    print("ARE YOU A DONUT IT'S HIGHER GUESS HIGHER YOU DUMB FATSO")
    game(difficulty)
  if guess == secret:
    print("You got it right, loser! WANT A COOKIE???? YOU FATSO")
    if difficulty == "easy":
      print("Too easy of a level for you, let's up the difficulty, it'll be easy dumbo")
      difficulty = "..."
      game(difficulty)
      
    
game(difficulty)




  

