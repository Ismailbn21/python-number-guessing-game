import random

while True:
    secret_number = random.randint(1, 30)
    attempts = 0
    max_attempts = 3

    print("Welcome to the number guessing game! Guess a number from 1 to 30. You have 3 attempts.")

    while attempts < max_attempts:
        try:
            guess = int(input("What is your guess? :"))

        except ValueError:
            print("Invalid input! Please enter a valid number (digits only).")
            continue
        attempts += 1
        
        if guess == secret_number:
            print("Good job! You got it right.")
            break

        elif guess < secret_number:
            print(f"A little bit up! The secret number is higher. (You have {max_attempts - attempts} attempts left!)")

        else:
            print(f"A little bit down! The secret number is lower. (You have {max_attempts - attempts} attempts left!)")

    if attempts == max_attempts and guess != secret_number:
        print(f"Game over! You have no more attempts. The secret number was: {secret_number}")

    play_again = input("Do you want to play again? (yes/no) :").lower()

    if play_again == "yes":
        print("\n--- Starting New Game ---")
      

    else:
        print(" Thanks for playing the game. goodbye!")
        break  
