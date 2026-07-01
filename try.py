a=(input("Enter your name:"))
n=int(input("How many items you want to buy? \n"))
list=[]
totalbill=0
for i in range(n):
    item=input("Enter the name of the item: ")
    price=float(input("Enter the price of the item: "))
    list.append((item, price))
    totalbill+=price
#  print(f"{a}, you have added {item} costing ${price:.2f} to your cart.")
# f tells look inside the brackets and replace it with the value of the variable. 
#The :.2 f means to format the number as a float with 2 decimal places.
if   totalbill>=1000:
    discount=totalbill*0.2      
elif totalbill>=500:
    discount=totalbill*0.1
elif totalbill>=200:
    discount=totalbill*0.05
else:
    discount=0            #no discount for bills less than 200 rupees
totalbill1=totalbill-discount
print(f"Receipt\n{a},your purchased items are:")
for item, price in list:
    print(f"- {item}: {price:.2f}rupees")
print(f"Total bill: {totalbill:.2f}rupees")
print("Discount amount:",discount )
print("Amount to be paid:", totalbill1)