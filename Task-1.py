'''#1) Shopping Cart: Discount at the Right Time

prices = [1200,450,350]
subtotal = 0
for price in prices:
    subtotal+=price
    if subtotal>2000:
        Discount = subtotal*0.10
else:
    discount = 0
    FinalBill = subtotal-discount
print("Subtotal:{f'2}.format(subtotal)")
print("Discount:{f'2}.format(discount)")
print("FinalBil:{f'2}.format(finalbill)")

#2)Guessing Game:Quit Without Using a Guess

guesses = [10,40,25,99]
count = 0
for num in guesses:
    if num == 0:
        print("Game Cancelled")
        count+=1
    if num < 25:
        print("Too Low")
    if num == 25:
        print("Too High")
else:
    print("Correct guess")


#3)Email Report:Exact Domain Match

emails = ['ravi@codegnan.com','a@gmail.com','hr@codegnan.com']
count = 0
for email in emails:
    domain = email.split('@')[1]
    print(domain)
    if domain == 'codegnan.com':
        count = count+1
print("codegnan emails",count)

#4)ATM PIN:Stop at the correct Attempt

attempts = ["1111","2222","3333","1234"]
#attempts = ["1111","2222","1234"]
correct_pin ='1234'
count = 0
for pin in attempts:
    count += 1
    if pin == correct_pin:
        print("Access Granted")
        break
    if count == 3:
        print("Card Blocked")
        break
print("Attempts used :",count)
'''

#5) QUIZ GAME: Score,Lives and Two Stop conditions

answers= []
score = 0
lives = 3
count = 0
for answer in answers:
    count+=1
    if answer == 'python':
        score+=10
    else:
        lives-=1
    if score == 30:
        print("You Win")
        break
    if lives ==0:
        print("Game Over")
        break
    print("Score:",score)
    print("Lives Remaining:",lives)
    print("Answer Used:",count)


