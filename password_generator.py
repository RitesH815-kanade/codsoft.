import random
import string

print("===== Password Generator =====")

# Ask user for password length
length = int(input("Enter desired password length: "))

# Define character sets
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation

# Combine all characters
all_characters = lowercase + uppercase + digits + symbols

# Generate password
password = ""
for i in range(length):
    password += random.choice(all_characters)

# Display password
print("\nGenerated Password:")
print(password)
