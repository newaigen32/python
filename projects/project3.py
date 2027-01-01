Trip_name = "Goa_trip"
Year = 2027
travel_time = 475
people = 4
food_per_person = 500
days = 5
hotel_cost = 6000
petrol_cost = 8000
budget = 30000
discount = 15
leave_days = 6

hours = travel_time // 60
minutes = travel_time % 60

trip_details = Trip_name + " " + str(Year)
total_friends = people * 2
total_food_cost = food_per_person * total_friends * days
total_trip_cost = total_food_cost + hotel_cost + petrol_cost
discount_amount = total_trip_cost * discount / 100
total_trip_cost -= discount_amount
budget_left = budget - total_trip_cost
cost_per_person = total_trip_cost / total_friends
goa_trip = "Goa" in Trip_name

print("trip_details: " + str(trip_details))
print("travel_time: " + str(hours) + " hours " + str(minutes) + " minutes ")
print("total_friends: " + str(total_friends))
print("total_food_cost: " + str(total_food_cost))
print("total_trip_cost: " + str(total_trip_cost))
print("budget_left: " + str(budget_left))
print("cost_per_person: " + str(cost_per_person))
print("discount_amount: " + str(discount_amount))
print("goa_trip: " + str(goa_trip))
print("money ok: " + str(total_trip_cost <= budget))
print("leave ok: " + str(leave_days <= days))