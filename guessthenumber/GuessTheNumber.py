import random

def stateNumber():
    return random.randrange(1,100)

def guessTheNumber():
    uniqueNumber=stateNumber()
    attempts=0
    while True:
        try:
            user_input=int(input('Guess the number:- '))
            attempts+=1
            if user_input < uniqueNumber:
                print("number is Greater")
            elif user_input > uniqueNumber:
                print('number is lesser')
            else:
                print(f'You found the number in {attempts} and the number is {uniqueNumber}',)
                break
        except:
            print('Print Valid Number')
   

if __name__=="__main__":
    guessTheNumber()
