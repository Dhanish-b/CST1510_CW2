from pathlib import Path
import bcrypt

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def user_exists(username, path=USERS_FILE):
    """True if this username is already in the file."""
    if not path.exists():
        return False
    with open(path, "r") as file:
        for line in file:
            stored_name, _ = line.strip().split(",", 1)
            if stored_name.lower() == username.lower():
                return True
    return False


def register_user(username, password, path=USERS_FILE):
    """Add a new user. Returns (True or False, a message)."""
    username = username.strip()
    if not username or "," in username:
        return False, "Username cannot be empty or contain a comma."
    if len(username) < 3:
        return False,"Username must be at least 3 characters."
    if not username.isalnum():
        return False,"Username must contain only letters and numbers."
    if len(password) < 8:
        return False,"Password must be at least 8 characters."
    if password == username:
        return False,"Password cannot be the same as the username."
    if password.strip() =="":
        return False, "Password cannot be empty."
    if not any (c.islower() for c in password):
        return False,"Password must contain at least one lowercase letter."
    if not any (c.isupper() for c in password):
        return False,"Password must contain at least one uppercase letter."
    if not any (c.isdigit()for c in password):
        return False, "Password must contain at least a digit."
    if not any (c.isalnum() for c in password[1:]):
        return False, "Password must contain at least one alphanumeric character."
    if any(c.isspace() for c in password):
        return False,"Password cannot contain spaces."
    if user_exists(username, path):
        return False, "That username is already taken."

    path.parent.mkdir(exist_ok=True)
    with open(path, "a") as file:
        file.write(f"{username},{generate_hash(password)}\n")
    return True, "Registered. You can log in now."


def login_user(username, password, path=USERS_FILE):
    """Check a username and password. Returns (True or False, a message)."""
    if path.exists():
        with open(path, "r") as file:
            for line in file:
                stored_name, stored_hash = line.strip().split(",", 1)
                if stored_name.lower() == username.strip().lower():
                    if is_valid_hash(password, stored_hash):
                        return True, "Welcome back!"
                    break
    return False, "Wrong username or password."      # the same message for both problems, on purpose


def main():
    """A small menu to try it out."""
    while True:
        print("\n===== USER AUTHENTICATION =====")
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input("Choose an option: ")
        #exit the program 
        if choice == "3":
            print("Goodbye!")
            break
        # Register a new user 
        elif choice == "1":
            print("\n REGISTRATION")
            while True:
             print("\nUsername must be: ")
             print(" - At least 3 characters")
             print(" - No special character can be used.")
             print(" - Must be  unique")
             username = input("Enter Username: ")
             #checks username 
             if not username.strip():
                print("ERROR: Username cannot be empty.")
                continue
             if len(username.strip()) < 3:
                 print("ERROR: Username must be at least 3 characters.")
                 continue
             if not username.isalnum():
                 print("ERROR: Username must contain only letters and numbers.")
                 continue
             if user_exists(username):
                 print("ERROR: That username is already exists.Try another.")
                 continue
             break 
            #password requirements
            while True:
    
             print("\nPassword must be: ")
             print("- At least 8 characters long")
             print("- one lowercase letter ")
             print("- one uppercase letter")
             print("- one digit")
             print("- one special character")
             print("- cannot contain spaces")

             password = input("Enter Password: ")
             #validate password usinmg function register user
             ok, message = register_user(username, password)
             if not ok:
                 print("ERROR: " , message)
                 print("Please enter your password again")
                 continue
             confirm_password = input("Confirm Password: ")

             if password != confirm_password:
                 print("ERROR: Passwords do not match.")
                 print("Please enter your password again")
                 continue
             
             print ("Registration successful!",message)
             break
            #Login a user 
        elif choice == "2":
            print("/n===== LOGIN =====")
            while True:
              username = input("Enter Username: ")
              password = input("Enter Password: ")
              ok, message = login_user(username, password)
              if ok:
                    print("Login successful!", message)
                    break
              else:
                    print("ERROR: " , message)
                    print("Please try again.")
                    retry = input("Would you like to try again? (yes/no): ").lower()
                    if retry != "yes":
                        break
        #Invalid menu
        else:
           print("Invalid choice. Chose 1, 2, or 3.")

if __name__ == "__main__":
    main()

