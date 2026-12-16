print("||Welcome to the Number Guessing Name||")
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


    count = 1
    while count <=5:

        count +=1
        
        guess = int(input("enter your guess:"))

        if(guess<=0 or guess>=11):
            print("Invalid input,input a number between 1 and 10")

        if guess == num:
            print("you won!!,the correct number is:",num)
            print("attempts taken:",count)
            break
            

        elif guess> num:
            print("too high..")
            

        elif guess<num:
            print("too low..")
    
    if guess!=num:
        print("you lose!! actuall number is :",num," try again...")




while True:
    match choice:
        case 1:
            easy_level()

        case 2:
            pass

        case 3:
            pass
        
        case _:
            print("invalid input")

    play_again = input("do you want to play again?(yes/no):")
    if play_again.lower() != "yess":
        print("thanks for playing..")
        break
