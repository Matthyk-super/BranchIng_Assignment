kw = int(input("Enter the KW hours used:"))
rateLessOneT = 0.07633
rateGreaterThanOneT = 0.09259
bill = 0
secondbill = 0

if(kw <= 1000):
    bill = kw * rateLessOneT
    print("Amount owed is:$", bill)
else:
    kw >= 1000
    over = int(input("Please give the remaining hours that exceed the first 1000:"))
    secondbill = over * rateGreaterThanOneT
    totalbill = 76.33 + secondbill
    print("Amount owed is:$",totalbill)
