import random
while True:
  choice = input("roll the dice y/n:").lower()

  if choice == 'y':
    numbers= random.randint(1,6)
    print(f"{numbers}")

  elif choice == 'n':
    print("thank you fir your respond")
    break
  else :
    print("please enter valid input")


