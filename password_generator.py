import random
import string


def generate_password():
    """Generate a strong password with user-specified length."""
    
    # Define character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special_chars = string.punctuation
    
    # All characters combined
    all_characters = uppercase + lowercase + digits + special_chars
    
    # Display header
    print("=== Strong Password Generator ===")
    
    # Get password length from user with validation
    while True:
        try:
            length = int(input("Enter password length: "))
            if length < 8:
                print("Password length must be at least 8 characters.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
    
    # Ensure at least one character from each category
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(special_chars)
    ]
    
    # Fill the rest of the password with random characters from all sets
    for _ in range(length - 4):
        password.append(random.choice(all_characters))
    
    # Randomly shuffle the password characters
    random.shuffle(password)
    
    # Convert list to string
    password_str = ''.join(password)
    
    # Display the generated password clearly
    print(f"Generated Password: {password_str}")


if __name__ == "__main__":
    generate_password()
