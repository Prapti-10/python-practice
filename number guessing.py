import random as r
numbers = r.randrange(1,100)
while True:
 try:
  number_gusses = int(input("enter your number:"))

  if numbers < number_gusses:
      print("number is low")
  elif numbers > number_gusses:
      print("number is large")
  else :
      print("congrats you guess the number correct")
      break
 except ValueError:
     print("enter valid number")
