item1 = "Rice"
item2 = "bag"
# Item = (item1  item2)
price = 50
subject = "rice is in th`e bag"
total = price + 20

print("=" * 20)

print("item:" + item1 + " " + item2)
# print(Item)
print("total: " + str(total))
print("price: " + str(price))
print("average: " + str(total / 2))
print("price <= 300: " + str(price <= 300))
print("rice" in subject)
