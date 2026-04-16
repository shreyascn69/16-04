# import random

# def play_game():
#     number = random.randint(1, 100)
#     attempts = 0
#     max_attempts = 7

#     print("Welcome to the Number Guessing Game!")
#     print("Guess a number between 1 and 100")

#     while attempts < max_attempts:
#         try:
#             guess = int(input("Enter your guess: "))
#         except ValueError:
#             print("Invalid input! Enter a number.")
#             continue

#         attempts += 1

#         if guess == number:
#             print(f"Correct! You guessed it in {attempts} attempts.")
#             return attempts
#         elif guess < number:
#             print("Too low!")
#         else:
#             print("Too high!")

#         print(f"Attempts left: {max_attempts - attempts}")

#     print(f"Game Over! The number was {number}")
#     return None

# def main():
#     scores = []

#     while True:
#         result = play_game()

#         if result:
#             scores.append(result)

#         choice = input("Do you want to play again? (yes/no): ").lower()

#         if choice != "yes":
#             break

#     if scores:
#         print("Your Scores:", scores)
#         print("Best Score:", min(scores))
#     else:
#         print("No successful attempts recorded.")

#     print("Thanks for playing!")

# if __name__ == "__main__":
#     main()