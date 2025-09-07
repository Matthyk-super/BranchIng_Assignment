kwHours = int(input("Enter the KW hours used:"))
rateKwUpToThousandHours = 0.07633
rateKwMoreThousandHours = 0.09259
bill = 0
billOverThousandHours = 0

if kwHours <= 1000:
    # calculate final total bill
    bill = kwHours * rateKwUpToThousandHours
    print("Amount owed is:$", bill)
else:
    # get hours exceeding 1000 hours
    overThousandHours = kwHours - 1000
    # get amount owed for the first 1000 hours
    billFirstThousandHours = 1000 * rateKwUpToThousandHours
    # get amount owed for the exceeding hours
    billOverThousandHours = overThousandHours * rateKwMoreThousandHours
    # calculate final total bill
    bill = billFirstThousandHours + billOverThousandHours
    print("Amount owed is:$",bill)
