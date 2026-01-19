import random
import os

def clear_screen():
    # Clear the console screen for better readability
    input("Press Enter to continue...")
    os.system('cls' if os.name == 'nt' else 'clear')


class LoginSystem:
    # A simple login system to register and authenticate users
    userFile = "user.txt"

    def checkUserExist(self, username):
        try:
            with open(self.userFile, "r") as file:
                for line in file:
                    if line.strip().split()[0] == username:
                        return True
        except FileNotFoundError:
            return False
        return False

    def registerUser(self):
        print("======== User Registration ========")
        userName = input("Enter a username to register: ")
        while self.checkUserExist(userName):
            print("Username already exists. Please choose a different username.")
            userName = input("Enter a username to register: ")
        password = input("Enter a password: ")
        with open(self.userFile, "a") as file:
            file.write(f"{userName} {password}\n")
        print("User registered successfully!")
        

    def loginUser(self):
        print("======== User Login ========")
        userName = input("Enter your username: ")
        password = input("Enter your password: ")
        try:
            with open(self.userFile, "r") as file:
                for line in file:
                    stored_user, stored_pass = line.strip().split()
                    if stored_user == userName and stored_pass == password:
                        print("Login successful!")
                        print(f"Welcome, {userName}!")
                        return True
        except FileNotFoundError:
            print("No users registered yet.")
            return False
        print("Invalid username or password. Please try again.")
        return False


class GuessMaster:
    def __init__(self):
        self.login_system = LoginSystem()
        self.is_logged_in = False
        self.target_number = random.randint(1, 100)
        self.attempts = 0
        self.max_attempts = 5
        self.hint_used = False

    def start_game(self):
        print("🎮 Welcome to Guess Master!")
        while not self.is_logged_in:
            print("1. Register")
            print("2. Login")
            print("0. Exit")
            choice = input("Choose an option: ")
            if choice == '1':
                self.login_system.registerUser()
                print("Please log in to start the game.")
                clear_screen()
            elif choice == '2':
                self.is_logged_in = self.login_system.loginUser()
                if self.is_logged_in:
                    clear_screen()
            elif choice == '0':
                print("Good Bye :)")
                print("Exiting....")
                return
            else:
                print("Invalid choice. Please try again.")
        self.play_game()

    def play_game(self):
        print("Guess the number between 1 and 100!")
        while self.attempts < self.max_attempts:
            user_input = input(f"Attempt {self.attempts + 1}/{self.max_attempts}: Enter your guess or type 'hint': ").strip().lower()

            if user_input == 'hint':
                if not self.hint_used:
                    self.give_hint()
                    self.hint_used = True
                else:
                    print("You've already used your hint!")
                continue

            try:
                guess = int(user_input)
                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue
            except ValueError:
                print("Invalid input. Please enter a valid number or type 'hint'.")
                continue

            self.attempts += 1

            if guess < self.target_number:
                print("Too low! Try again.")
            elif guess > self.target_number:
                print("Too high! Try again.")
            else:
                print(f"🎉 Congratulations! You've guessed the number {self.target_number} in {self.attempts} attempts!")
                self.replay_game()
                return


        print(f"❌ Sorry, you've used all your attempts. The number was {self.target_number}.")
        self.replay_game()

    def give_hint(self):
        print("======== HINT ========")
        if self.target_number % 2 == 0:
            print("The number is EVEN.")
        else:
            print("The number is ODD.")

        if self.target_number % 5 == 0:
            print("The number is divisible by 5.")

        lower_bound = max(1, self.target_number - 10)
        upper_bound = min(100, self.target_number + 10)
        print(f"The number is between {lower_bound} and {upper_bound}.")
        print("======================")

    def replay_game(self):
        choice = input("Do you want to play again? (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            self.target_number = random.randint(1, 100)
            self.attempts = 0
            self.hint_used = False
            clear_screen()
            self.play_game()
        else:
            print("Thank you for playing! Goodbye!")

if __name__ == "__main__":
    game = GuessMaster()
    game.start_game()
