import random
number=random.randint(1,20)
guess=0
attempts=0
print("Guess the number between 1 to 20)")

while (guess!=number):
  guess=int(input("Give your guess: "))
  if(guess<number):
    print("Low,Go higher")
  elif(guess>number):
     print("high,Go lower")
  elif(guess==number):
    print("Congrats you have guessed the number")



