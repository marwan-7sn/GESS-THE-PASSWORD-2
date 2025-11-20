import  random
choice = int (input ("please gess a number between 1 and 10 : \n"))
correct_password = random.randint(1,10)
while choice != correct_password :
    if choice > correct_password :
        choice=int(input("two high ! , Guess again : \n"))
    else :
        choice=int(input("two low ! , Guess again : \n"))
print("congratulations ! you guessed the number correctly")