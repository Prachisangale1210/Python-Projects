import random
letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J','K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T','U', 'V', 'W', 'X', 'Y', 'Z','a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j','k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't','u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
special_characters = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+', '[', ']', '{', '}', '|', ';', ':', ',', '.', '<', '>', '/', '?']

password_length = int(input("Enter the desired password length: "))
input_letters = int(input("Enter the number of letters you want in your password: "))
numbers_count = int(input("Enter the number of numbers you want in your password: "))
special_characters_count = int(input("Enter the number of special characters you want in your password: "))

password = []
for i in range(input_letters):
    password.append(random.choice(letters))

for i in range(numbers_count):
    password.append(random.choice(numbers))

for i in range(special_characters_count):
    password.append(random.choice(special_characters))

random.shuffle(password)
final_password = ''.join(password)

print("Your generated password is:", final_password)