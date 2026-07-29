import random
import string

# Constants
FILENAME = "passwords.txt"

def load_passwords(filename=FILENAME):
    """Load existing passwords from the file into a dictionary."""
    data = {}
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if not line:          # skip empty lines
                    continue
                parts = line.split(":", 1)  # split only on the first colon
                if len(parts) == 2:
                    site, pwd = parts
                    data[site] = pwd
    except FileNotFoundError:
        # No file yet – start with an empty dictionary
        pass
    return data

def save_passwords(data, filename=FILENAME):
    """Write the entire dictionary back to the file (overwrites)."""
    with open(filename, "w") as file:
        for site, pwd in data.items():
            file.write(f"{site}:{pwd}\n")

def generate_password(length=12):
    """Generate a strong random password with letters, digits, and symbols."""
    chars = string.ascii_letters + string.digits + "!@#$%^&*+-="
    return "".join(random.choice(chars) for _ in range(length))

def main():
    # Load existing data
    passwords = load_passwords()

    while True:
        print("\n--- Personal Password Manager ---")
        print("1. Save Password")
        print("2. View Saved Passwords")
        print("3. Generate Random Password")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            site = input("Enter website URL: ").strip()
            if not site:
                print("Website URL cannot be empty.")
                continue

            pwd = input("Enter password: ").strip()
            if not pwd:
                print("Password cannot be empty.")
                continue

            # Update dictionary (overwrites if site already exists)
            passwords[site] = pwd
            save_passwords(passwords)   # save all data to file
            print(f"Password for {site} saved successfully!")

        elif choice == "2":
            if not passwords:
                print("No saved passwords found.")
            else:
                print("\nSaved Credentials:")
                # Sort alphabetically for nicer display
                for site, pwd in sorted(passwords.items()):
                    print(f"Site: {site} | Password: {pwd}")

        elif choice == "3":
            try:
                length = int(input("Desired password length (default 12): ") or 12)
                if length < 4:
                    print("Length too short, using 8.")
                    length = 8
            except ValueError:
                length = 12
            new_pwd = generate_password(length)
            print(f"Generated Password: {new_pwd}")

        elif choice == "4":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid input. Please choose 1–4.")

if __name__ == "__main__":
    main()