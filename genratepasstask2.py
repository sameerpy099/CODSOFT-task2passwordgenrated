import random
import string

def generate_password(length):

    
    if length < 4:
        return "Password length should be at least 4 characters."

  
    letters = string.ascii_letters   
    digits = string.digits           
    symbols = string.punctuation     

  
    all_chars = letters + digits + symbols


    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]


    password += random.choices(all_chars, k=length - 3)


    random.shuffle(password)


    return ''.join(password)


def main():
    print("== Password Generator ==")

    while True:
        try:
            length = int(input("Enter desired password length (minimum 4): "))
            password = generate_password(length)
            print(f"\nYour Secure Password: {password}\n")


            again = input("Generate another password? (y/n): ").lower()
            if again != 'y':
                print("Thank you for using the Password Generator! ")
                break

        except ValueError:
            print(" Invalid input! Please enter a number.")


# Run program
if __name__ == "__main__":
    main()
