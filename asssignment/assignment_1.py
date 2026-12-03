import math

restaurant_location = (6, 7)

Delivery_people = [
    {"id": "D101", "name": "Karthik", "location": (10, 15), "status": 1, "deliveries": 8, "rating": 5, "idle_time": 10},
    {"id": "D102", "name": "Sarala",   "location": (9, 8),   "status": 1, "deliveries": 4, "rating": 4, "idle_time": 30},
    {"id": "D103", "name": "Himanshu", "location": (9, 8),   "status": 0, "deliveries": 4, "rating": 3, "idle_time": 5},
    {"id": "D104", "name": "Ganesh",  "location": (11, 9),  "status": 1, "deliveries": 2, "rating": 3, "idle_time": 15}
]

def get_distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

best_partner = None

for people in Delivery_people:
    if people["status"] != 1:
        continue
    
    people["distance"] = get_distance(people["location"], restaurant_location)

    if best_partner is None:
        best_partner = people       
    else:
        if people["deliveries"] < best_partner["deliveries"]:
            best_partner = people
        elif people["deliveries"] == best_partner["deliveries"]:
            if people["rating"] > best_partner["rating"]:
                best_partner = people
            elif people["rating"] == best_partner["rating"]:
                if people["distance"] < best_partner["distance"]:
                    best_partner = people
                elif people["distance"] == best_partner["distance"]:
                    if people["idle_time"] > best_partner["idle_time"]:
                        best_partner = people

if best_partner is not None:
    best_partner["status"] = 0
    best_partner["deliveries"] += 1
    print(f"Sample Output:")
    print(f"Delivery Assigned to {best_partner['id']}")
else:
    print("All delivery partners are busy. Order added to waiting queue.")