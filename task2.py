#banking system
balance = 0
running = True

#main loo0\p
while running:
    print("1. check Balance")
    print("2. Deposit Money")
    print("Withdraw Money")
    print("4. Exit")

choice = input("Enter Your choice(1-4):")
if choice == "1":
    print(f"Your Balance is:${balance:.2f}")
elif choice == "2":
    amount = float(input("Enter amount to Deposit"))
    if amount>0:
        balance += amount 
        print(f"${amount} Deposit successful!")
    else:
        print("Invalid amount. Please enter a Positive Number.")

elif choice == "3":
    amount = float(input("Enter Amount to Withdraw: $"))

    if amount > balance:
        print("Insufficient Funds!")
    elif amount <= 0:
        print("Invalid amount. Please enter a positive number")
    else:
        balance -= amount 
        print(f"${amount} Withdrawal Successful!")
elif choice == "4":
    print("Thank you for using our banking system.")
    running = False





#create a list of students and print each using a FOR loop

students = {"Nsanse", "Amake", "Amaka" , "kisha"}:
for students in["Nsanse", "Amake", "Amaka" , "kisha"]:
    print(students)