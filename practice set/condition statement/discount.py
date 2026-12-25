# Calculate a discount on a total based amount.
price=int(input("Enter the price of product :"))
discount=int(input("Enter discount in price :"))
amount=price-(price*discount/100)
print("Final amount is :",amount)