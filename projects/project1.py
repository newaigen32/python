# You buy 2 notebooks for 100 each. Delivery is 40. The discount is 10 percent.

tshirt_price = 250
quantity = 4
delivery = 50
discount = 20

total_items = tshirt_price * quantity
discount_amount = total_items * discount / 100
final_total = total_items + delivery - discount_amount

print("=" * 20)

print("item total: " + str(total_items))
print("discount: " + str(discount_amount))
print("final total: " + str(final_total))