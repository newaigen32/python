biryani = 650
starters = 350
drinks = 200
friends = 7
tip_amount = 10
money_each = 200

bill = biryani + starters + drinks
tip = bill * tip_amount / 100
bill += tip
share = round(bill / friends)
can_pay = share <= money_each and friends >= 5

print("Total Bill: " + str(bill))
print("Total Tip: " + str(tip))
print("Total Share: " + str(share))
print("can_pay: " + str(can_pay))