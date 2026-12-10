countup=0
bill=0
change=0
Mealdeal=0
total=0


print("1.  Coffee:       £3.20")
print("2.  Cake Slice:   £2.30")
print("3.  Tea:          £2.80")
print("3.  Sandwich      £3.70")

while True:
    order = input("Item name/number, or 'done' ")
    if order == "done":
        break

    elif order == "1" or order.lower() == "coffee":
        total = total + 3.20
        countup = countup+ 3.20
        print ("your total so far is:   £", countup)

    elif order == "2" or order.lower() == "cake slice":
        total = total + 2.30
        countup = countup + 2.30
        print ("your total so far is:   £", countup)

    elif order == "3" or order.lower() == "tea":
        total = total + 2.80
        countup = countup + 2.80
        print ("your total so far is:   £", countup)

    elif order == "4" or order.lower() == "sandwich":
        total = total + 3.70
        countup = countup + 3.70
        print ("your total so far is:   £", countup)

    else:
        print ("Sorry, we dont have that.")
print ("The total so far is: £", round(total, 2))

change=float(input("Input your payment: £ "))
bill = change - total
if bill <= total:
    print ("you owe: £", abs(bill))
    if bill < 0:
        print ("you have not paid enough, you owe: £", abs(bill), "please pay the remaining amount.")