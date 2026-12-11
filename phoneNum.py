# silly makes up phone numbers for no reason
import random

num = []
phonenumbers = []

while True:
  give = input("Need a new phone number? Press enter or exit: ")
  if give == "":
      number = random.randint(10000000000,99999999999)

      res = list(map(int, str(number)))
      n1 = res[0:3]
      n2 = res[4:7]
      n3 = res[8:12]
      if number in phonenumbers:
        continue
      else:
        print("(" + ''.join(map(str, n1)) + ")" + ''.join(map(str, n2)) + "-" + ''.join(map(str, n3)))
        phonenumbers.append(number)
  elif give == "exit":
    break
