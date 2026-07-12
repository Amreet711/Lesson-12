notes=[100,50,10,5]
serving=True
while serving:
    name=input("Please enter your name:")
    amount=input(f"Hello {name}, please enter how much money you would like:")
    if amount <= 0:
        print("Invalid Entery")
        temp=amount
    while amount >= 100:
        temp//=100
    print("$100 x ",temp)
    while temp >= 10:
        tem

