#Number guessing game in Python.
import random
print("Welcome to The Number Guessing Game ! ")
secret= random.randint(1,20)

while True:
    guess=int(input("Guess any number from (1-20) :"))
    if guess==secret:
       print("Correct ! You Guessed it")
       break
    elif  guess < secret :
      print("Too low! Try Again.")
    else:
        print("Too high! Try Again.")