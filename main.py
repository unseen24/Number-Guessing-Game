import random as r

def main():
    #display welcome message
    print("Welcome to the Number Guessing Game!\n")
    print("I'm thinking of a number between 1 and 100. You have 5 chances to guess the correct number.")
    print("Please select the difficulty level:\n")
    print("1. Easy (10 chances)\n2. Medium (5 chances)\n3. Hard (3 chances)")

    ans = 'Y'
    while ans.upper() != 'N':
        
        try:
            difficulty = int(input("Enter your choice: "))
            
            if difficulty == 1:
                chance = 10
            elif difficulty == 2:
                chance = 5
            elif difficulty == 3:
                chance = 3
            else:
                print("Input difficulty from 1-3 only")
                continue 

            #random between 1 and 100
            num = r.randint(1, 100)
            attempts = 0
            c = chance

            #difficulty or number of chances
            while c != 0:
                guess = int(input("Enter your guess: "))

                if guess != num:
                    print("Wrong!")
                    hint(guess, num) #if guessed number is greater or less than

                    c -= 1
                    print(f"Attempts left: {c}")

                    attempts += 1
                else:
                    print(f"Correct! You guessed the number in {attempts}")
                    break  

            ans = input("Wanna play again? (Y/N): ")
                
        except ValueError:
            print("Input difficulty from 1-3 only")

def hint(guess, num):
    if num > guess:
        print(f"The number is greater than {guess}")
    else: 
        print(f"The number is less than {guess}")

if __name__ == '__main__':
    main()