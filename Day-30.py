'''
Built-In Module  --> math,os,sys,platform,random,time,datetime...
'''
#pip install <module>
import math     #it has all math constants,trignometric and basic math function

'''#print(help(math))   #we can use help(obj) to get complete reference
print(math.ceil(2.1))  #returns the next higher value
print(math.floor(2.9)) #returns the lowest value of given value --> int
print(math.e)  #returns exponential value
print(math.exp(2))
print(math.log(2))
print(math.log10(2))
print(math.pi)
print(math.factorial(54))
print(math.pow(3,5)) #returns x**y
print(math.sqrt(6))
print(math.trunc(3.5))
print(math.modf(5.43))   #returnsreal and integral part

#Os module --> Os module provides functions to interact with the operating system
import os
#Current directory

print(os.getcwd())   #returns current working directory
print(os.listdir())   #returns the list of all files and folders in CWD..
for i in os.listdir():
    print(i)
#we can also create a folder and remove a folder
#print(os.mkdir("Mamatha"))
#print(os.removedirs("Mamatha"))  #removes permanently  
print(os.path.exists("Mamatha"))  #checks for existance

#sys --> System specific parameters and functions..
import sys
print(f'Python Version: {sys.version}')
print(sys.path)

#platfrom --> System and Platform Information
import platform
print(platform.system())  #returns OS name
print(platform.release())  #returns OS release version
print(platform.processor()) #returns processor typle
'''
#random --> generating random numbers and choice
import random,time
#print(random.random()) #returns a value in interval of [0,1) to generate random integers
#print(random.randint(1,10)) #returns random integer in [a,b]
#OTP Generation
'''for i in range(10):
    print(random.randint(1000,9999))
    time.sleep(3)   #we can keep number of seconds as input

#lets get a word
user = input("Enter any -->Rock,Paper,Scissors").lower()
print(user)
system = random.choice(["rock","paper","scissors"])
print(system)
# Rock Paper Scissors Game
import random
user = input("Enter any --> Rock, Paper, Scissors: ").lower()

system = random.choice(['rock', 'paper', 'scissors'])

print("User Choice:", user)
print("Computer Choice:", system)

if user not in ['rock', 'paper', 'scissors']:
    print("Invalid Input! Please enter Rock, Paper or Scissors.")

elif user == system:
    print("Match Draw!")

elif (user == 'rock' and system == 'scissors') or \
     (user == 'paper' and system == 'rock') or \
     (user == 'scissors' and system == 'paper'):
    print("Congratulations! You Won!")

else:
    print("Computer Won! Better Luck Next Time.")


#Task --> Finish the Rock Paper Scissors game
when = ["Last year","Long back","Onceupon a time"]
who = ["Devera","Rocky Bhai"]
print(f"Here comes the story of {random.choice(who)} and is of {random.choice(when)}")
'''
#Task --> Build a Story  Generator..

import random

# Story Generator

when = ['Last Year', 'Long back', 'Once upon a time']

who = ['Devara', 'Rocky Bhai', 'Bahubali', 'Pushpa']

where = ['in a forest', 'in a kingdom', 'in a village', 'in a city']

what = ['fought against enemies', 'became a king',
        'saved the people', 'found a treasure']

print("----- STORY GENERATOR -----")

story = f"""
{random.choice(when)}, 
{random.choice(who)} was living {random.choice(where)}.

One day, he {random.choice(what)}.

And that was the beginning of a great adventure!
"""

print(story)


























