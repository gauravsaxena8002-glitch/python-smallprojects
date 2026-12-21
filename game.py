print("||Welcome to the Number Guessing Game||")
print("\n")
print("SELECT GAME LEVEL")
print("\n")
print("1.Easy(between 1 and 10)\n2.Medium(between 1 and 50)\n3.Hard(between 1 and 100)")
print("\n")

choice = int(input("enter your choice:"))


def easy_level():

    import random

    print("Enter the guess between 1 and 10.")
    print()
    print("You have only 5 attempts to guess the correct number.")

    num = random.randint(1,10)


    count = 0
    while count <5:

        
        guess = int(input("enter your guess:"))

        if(guess<=0 or guess>=11):
            print("Invalid input,input a number between 1 and 10")
            continue

        count +=1
        
        if guess == num:
            print("you won!!,the correct number is:",num)
            print("attempts taken:",count)
            break
            

        elif guess> num:
            print("too high..")
            

        elif guess<num:
            print("too low..")
    
    if guess!=num:
        print("you lose!! actuall number is :",num," better luck next time")

def medium_level():   
    
    import random

    print("Enter the guess between 1 and 50.")
    print()
    print("You have only 7 attempts to guess the correct number.")

    num = random.randint(1,50)


    count = 0
    while count <7:

        
        guess = int(input("enter your guess:"))

        if(guess<=0 or guess>=51):
            print("Invalid input,input a number between 1 and 50")
            continue

        count +=1
        
        if guess == num:
            print("you won!!,the correct number is:",num)
            print("attempts taken:",count)
            break

        if 1<=num - guess<=10 or 1<=guess - num<=10:
            if 0<num - guess <= 10:
                print("a little bit low")

            else:
                print("a little bit high")

        if 10<num - guess<=20 or 10<guess - num <=20:
            if 0<num - guess <=20:
                print("close but lower")

            else:
                print("close but higher")

        if 20<num - guess<=30 or 20<guess - num<=30:
            if 0<num - guess<=30:
                print("not even close,much lower")

            else:
                print("not even close,much higher")

        if 30<num - guess<=40 or 30<guess - num<=40:
            if 0<num - guess<=40:
                print("too low...")
        
            else:
                print("too high...")

        if 40<num - guess<50 or 40<guess - num<50:
                    if 0<num - guess<50:
                        print("very much lower")
                
                    else:
                        print("very much higher")
        
                    
    if guess!=num:
        print("you lose!! actuall number is :",num," better luck next time.")

def hard_level():

    import random

    print("Enter the guess between 1 and 100.")
    print()
    print("You have only 10 attempts to guess the correct number.")

    num = random.randint(1,100)


    count = 0
    while count <10:

        
        guess = int(input("enter your guess:"))

        if(guess<=0 or guess>=101):
            print("Invalid input,input a number between 1 and 100")
            continue

        count +=1
        
        if guess == num:
            print("you won!!,the correct number is:",num)
            print("attempts taken:",count)
            break

        if 1<=num - guess<=20 or 1<=guess - num<=20:
            if 0<num - guess <= 20:
                print("a little bit low")

            else:
                print("a little bit high")

        if 20<num - guess<=40 or 20<guess - num <=40:
            if 0<num - guess <=40:
                print("close but lower")

            else:
                print("close but higher")

        if 40<num - guess<=60 or 40<guess - num<=60:
            if 0<num - guess<=60:
                print("not even close,much lower")

            else:
                print("not even close,much higher")

        if 60<num - guess<=80 or 60<guess - num<=80:
            if 0<num - guess<=80:
                print("too low...")
        
            else:
                print("too high...")

        if 80<num - guess<100 or 80<guess - num<100:
                    if 0<num - guess<100:
                        print("very much lower")
                
                    else:
                        print("very much higher")
        
                    
    if guess!=num:
        print("you lose!! actuall number is :",num," better luck next time.")


while True:
    match choice:
        case 1:
            easy_level()

        case 2:
            medium_level()

        case 3:
            hard_level()
        
        case _:
            print("invalid input")

    play_again = input("do you want to play again?(yes/no):")
    if play_again.lower() != "yes":
        print("thanks for playing..")
        break
    else:
        choice = int(input("enter your choice:"))
