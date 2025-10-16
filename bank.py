#bank account programme
def is_balance():
  print(f"your balance is {balance}: ")
def debit():
  amount = float(input("enter the amount you want to deposit: "))
  if amount < 0:
      print("Enter the proper amount")
      return 0
  else:
      return amount
def withdraw():
  money = float(input("enter the withdraw amount: "))
  if money > balance:
      print("your balance is less than your withdraw amount")
  elif money<=0:
      print("enter valid amount")
      return 0
  else:
      return money
balance = 0
running = True
while running:
  print("1.show balance")
  print("2.deposit money")
  print("3.withdraw")
  print("4.Exit")
  
  choice = input("enter your choice(1-4): ")

  if choice == '1':
      is_balance()
      
  elif choice == '2':
      balance+=debit()
  elif choice == '3':
      balance-=withdraw()
      
  elif choice == '4':
      running =False
  else:
      print("it is not valid: ")

print("Thank you have a nice day ")
    