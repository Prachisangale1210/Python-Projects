import random
Rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

Paper ="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

Scissors ="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

your_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
if your_choice==0:
  print(Rock)
elif your_choice==1:
  print(Paper)
elif your_choice==2:
  print(Scissors)
else:
  print("Invalid Input")
  
print("Computer chose:")
computer_choice = random.randint(0,2)
if computer_choice==0:
  print(Rock)
elif computer_choice==1:
  print(Paper)
elif computer_choice==2:
  print(Scissors)

if(your_choice==computer_choice):
  print("Draw")
elif(your_choice==0 and computer_choice==1):
  print("Computer Won")
elif(your_choice==0 and computer_choice==2):
  print("You Won")
elif(your_choice==1 and computer_choice==0):
  print("You Won")
elif(your_choice==1 and computer_choice==2):
  print("Computer Won")
elif(your_choice==2 and computer_choice==0):
  print("Computer Won")
elif(your_choice==2 and computer_choice==1):
  print("You Won")