item1 = "Rice"
item2 = "bag"
# Item = (item1  item2)
price = 50
quantity = 2
delivery = 40
subject = "rice is in th`e bag"
total = price * quantity + delivery
total -=50

print("=" * 20)

print("item:" + item1 + " " + item2)
print("total: " + str(total))
print("price: " + str(price))
print("average: " + str(total / 2))
print("total <= 300: " + str(total <= 300))
print("rice" in subject)
print(total <= 300 and delivery < 50 )
