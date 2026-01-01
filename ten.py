# 1. Create a Python program that prompts the user to enter their age. 
# If the age is less than 18, print "You are a minor." If the age is 
# between 18 and 60, print "You are an adult." For ages over 60, print 
# "You are a senior citizen." The program should continue until the user 
# inputs "stop."

user=int(input('enter your age:'))
while True:
    if user<18:
        print('you are a minor')
    elif 18<=user<=60:
        print('you are an adult')
    elif user>60:
        print('you are a senior citizen')
    user_input=input('enter your age or type stop to end:')
    if user_input=='stop':
        break
    else:
        user=int(user_input)


# 2. Write a Python program that simulates waiting for a 
# specific vehicle, such as a "bus". The program should 
# repeatedly prompt the user to input the name of a vehicle. 
# If the input is not "bus", the program should print 
# "waiting" and continue. Once the user inputs "bus", the 
# program should print "finally the wait is over" and terminate the loop.

while True:
    vechicle=input('enter the name of vehicle:')
    if vechicle!='bus':
        print('waiting')
    else:
        print('wait is over')
        break

# 3. Write a Python program that continuously prompts the user 
# to input a fruit name. If the input is "apple," the program 
# should print "You got it!" and stop. Otherwise, it should 
# display "Try again" and continue.

while True:
    fruit=input('enter the name of fruit:')
    if fruit=='apple':
        print('you got it')
        break
    else:
        print('try again')


# 4. Create a Python program that asks the user to guess the password.
#  The program should keep asking until the user enters "open sesame."
#  For each incorrect guess, print "Wrong password, try again." 
# When the correct password is entered, print "Access granted!"

while True:
    password=input('enter the password:')
    if password=='open sesame':
        print('access granterd')
        break
    else:
        print('wrong password. Try again')
        


# 5. Generate a frequency table for the ratings list which is initialized below.
# Ratings = ['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+']
#     a.	Start by creating an empty dictionary named content_ratings
#     b.	Loop through the ratings list. For each iteration, complete the following:
#         If the rating is already in content_ratings then increment the frequency of that rating by 1.
#         Else, initialize the rating with a value of 1 inside the content_ratings dictionary.

Ratings = ['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+']
content_ratings={}
for i in Ratings:
    if i in content_ratings:
        content_ratings[i]=content_ratings.get(i,0)+1
    else:
        content_ratings[i]=1
print(content_ratings)

# in while loop

Ratings = ['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+']
content_ratings={}
i=0
while i<len(Ratings):
    if Ratings[i] in content_ratings:
        content_ratings[Ratings[i]]=content_ratings.get(Ratings[i],0)+1
    else:
        content_ratings[Ratings[i]]=1
    i+=1
print(content_ratings)


Ratings = ['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+']
content_ratings={}
i=0
while Ratings:
    rating=Ratings.pop(0)
    if rating in content_ratings:
        content_ratings[rating]=content_ratings.get(rating,0)+1
    else:
        content_ratings[rating]=1
print(content_ratings)


# 6. Write a Python program that generates a random number 
# between 1 and 10 and prompts the user to guess the number. 
# The program should provide hints such as "guess higher" or 
# "guess lower" based on the user's input. Once the user guesses
# the correct number, the program should display the number of 
# attempts it took to guess the correct number.

import random
number=random.randint(1,10)
attempts=0
while True:
    guess=int(input('guess the number between 1 to 10:'))
    attempts=attempts+1
    if guess<number:
        print('guess higher')
    elif guess>number:
        print('guess lower')
    else:
        print(f'congratulations! you guessed the correct number {number} in {attempts} attempts')
        break  



# 7. Write a Python program that simulates a login system. The program 
# should prompt the user to enter a username and password. If both are 
# correct (e.g., username is "admin" and password is "1234"), 
# print "Login successful" and exit. If either is incorrect, 
# print "Invalid credentials, try again." Allow the user up to 
# 3 attempts before locking them out with the message "Too many failed attempts."

attempts=0
while attempts<3:
    username=input('enter your username:')
    password=input('enter your password:')
    if username=='admin' and password=='1234':
        print('login successful')
        break
    else:
        attempts+=1
        print('invalid credentials, try again')


# 8. Write a Python program that simulates a basic arithmetic quiz. 
# Generate two random numbers between 1 and 30 and ask the user to 
# provide the result of their multiplication. If the answer is correct, 
# print "Correct!" and generate a new question. If the answer is wrong, 
# print "Incorrect, try again." Allow the user to stop the quiz when the 
# user enters "exit"

import random
while True:
    num1=random.randint(1,30)
    num2=random.randint(1,30)
    correct_answer=num1*num2
    user_input=input(f'what is the result of {num1} * {num2} (or type exit to quit):')
    if user_input=='exit':
        break
    elif int(user_input)==correct_answer:
        print('correct!')
    else:
        print('incorrect, try again.')


# 9. Write a Python program that prompts the user to enter a number. 
# The program should determine whether the number is prime or not. 
# If the number is prime, print "The number is prime." Otherwise, print
#  "The number is not prime." Continue prompting the user until they enter "exit."

while True:
    user_input=input('enter a number to check if it is prime (or type exit to quit):')
    if user_input=='exit':
        break
    number=int(user_input)
    if number>1:
        for i in range(2,number):
            if number%i==0:
                print('the number is not prime')
                break
        else:
            print('the number is prime')
    else:
        print('the number is not prime')



# 10. Write a Python program that asks the user to guess a pre-defined secret
#  word (e.g., "python"). Provide feedback like "Incorrect, try again" if the 
# guess is wrong. When the user guesses correctly, print "Congratulations, you
#  guessed the word!" Allow the user to exit the program by typing "quit."

secret_word='python'
while True:
    user_input=input('guess the secret word (or type quit to exit):')
    if user_input=='quit':
        break
    elif user_input==secret_word:
        print('congratulations, you guessed the word!')
        break
    else:
        print('incorrect, try again')



# 11. Write a Python program that prompts the user to repeatedly enter a name. 
# If the user enters the phrase "good luck," the program keeps track of how many 
# times the phrase has been entered. When the phrase has been entered three times, 
# the program should display a message stating "You typed good luck three times." 
# For each entry of "good luck" before the third occurrence, display the message 
# "You typed the same word [count] times." Continue this process until the phrase 
# has been entered three times.

count=0
while True:
    name=input('enter a name (or type good luck):')
    if name=='good luck':
        count+=1
        if count<3:
            print(f'you typed the same word {count} times.')
        else:
            print('you typed good luck three times.')
            break


# 12. Write a Python program that simulates a basic elevator system. The program should keep track of the elevator's current position and allow a user to travel to different floors until they choose to exit.
# Requirements
# a.	Starting State: The elevator should start on floor 1.
# b.	Continuous Loop: Use a while loop to repeatedly ask the user for a destination floor.
# c.	Input Handling: If the user enters 0, the program should print a goodbye message and terminate. If the user enters something that isn't a number, handle the error gracefully so the program doesn't crash.
# d.	Logic: If the target floor is higher than the current floor, print a â€˜Going upâ€™ message. If the target floor is lower than the current floor, print a â€˜Going downâ€™ message. If the user is already on the requested floor, inform them of that. 
# e.	State Update: After "moving," update the current floor to the target floor so the next movement starts from the new location.

current_floor=1
while True:
    user_input=input('enter the destination floor:')
    if user_input=='0':
        print('goodbye!')
        break
    try:
        target_floor=int(user_input)
        if target_floor>current_floor:
            print('going up')
        elif target_floor<current_floor:
            print('going down')
        else:
            print('you are already on the requested floor')
        current_floor=target_floor
    except ValueError:
        print('invalid input, please enter a number')