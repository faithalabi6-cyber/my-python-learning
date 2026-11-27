def atm():
  
  balance = 50000
  running = True
  

  while running:
    print("\n ====== ATM MENU ======")
    print("1. check_balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    user_choice = input("Enter a choice: ")
    if user_choice == "1":
       print(f"your balance is: ${balance}")
    elif user_choice == '2':
       new_balance = 0
       deposit = int(input(f'Enter deposit amount: '))
       new_balance += deposit + balance
       print(f'Deposit successful!\nYour balance is: ${new_balance}')
    elif user_choice == '3':
       new_balance = deposit + balance
       withdraw = int(input(f'Enter withdrawal amount: '))
       new_balance -= withdraw
       print(f"Withdrawal successful!\nYour balance is: ${new_balance}")
    elif user_choice == '4':
       print("Thank you for using our ATM.")
       running = False
    else:
       print(f'Invalid selection! Kindly select 1, 2, 3 or 4.')




  





atm()




