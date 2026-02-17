#program 1:
# E-Commerce Cart System
def calculate_total(cart_items):
    if not cart_items:
        return 0
    total = sum(cart_items.values())
    if len(cart_items) > 5:
        total *= 0.9  # Apply 10% discount
    return total
if __name__ == "__main__":
    cart_items = {
        'Laptop': 50000,
        'Headphones': 2000,
        'Mouse': 500,
        'Keyboard': 1500
    }
    total_price = calculate_total(cart_items)
    print("Total Price:", total_price)

#program 2:
#Restaurant Menu Management
def add_item(menu, item):
    if item not in menu:
        menu.append(item)
    return menu
def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} not found in menu.")
    return menu
def check_item(menu, item):
    if item in menu:
        return f"{item} is available"
    return f"{item} is not available"
if __name__ == "__main__":
    initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]
    add_item(initial_menu, "Tacos")
    remove_item(initial_menu, "Salad")
    print("Updated menu:", initial_menu)
    print("Availability:", check_item(initial_menu, "Pizza"))


#program 3:
#Classroom Performance Tracker
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def average(self):
        return round(sum(self.marks) / len(self.marks), 2)
def calculate_averages(students_dict):
    averages = {}
    for name, marks in students_dict.items():
        student = Student(name, marks)
        averages[name] = student.average()
    return averages
def find_top_performer(averages):
    return max(averages, key=averages.get)
if __name__ == "__main__":
    students = {
        "John": [85, 78, 92],
        "Alice": [88, 79, 95],
        "Bob": [70, 75, 80]
    }
    averages = calculate_averages(students)
    top_student = find_top_performer(averages)
    print("Average Marks:", averages)
    print("Top Performer:", top_student)
    
    
#program 4:
#Movie Ticket Booking System
def book_seat(total_seats, booked_seats, seat):
    if seat < 1 or seat > total_seats:
        print("Invalid seat number.")
    elif seat in booked_seats:
        print("Seat already booked.")
    else:
        booked_seats.append(seat)
    return booked_seats
def cancel_seat(booked_seats, seat):
    if seat in booked_seats:
        booked_seats.remove(seat)
    else:
        print("Seat not booked.")
    return booked_seats
def available_seats(total_seats, booked_seats):
    return [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]
if __name__ == "__main__":
    total_seats = 10
    booked_seats = [2, 5, 7]
    book_seat(total_seats, booked_seats, 3)
    cancel_seat(booked_seats, 5)
    print("Available seats:", available_seats(total_seats, booked_seats))

#program 5:
#Hospital Patient Management
def search_by_disease(patients, disease):
    result = [patient["Name"] for patient in patients if patient["Disease"] == disease]
    return result
if __name__ == "__main__":
    patients = [
        {"Name": "Alice", "Age": 30, "Disease": "Flu"},
        {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
        {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
    ]
    search_disease = "Flu"
    result = search_by_disease(patients, search_disease)
    print(f"Patients with {search_disease}:", result)

#program 6:
#Customer Feedback Analysis
def positive_feedback_percentage(ratings):
    if not ratings:
        return 0
    positive = sum(1 for r in ratings if r >= 4)
    percentage = (positive / len(ratings)) * 100
    return round(percentage, 2)
if __name__ == "__main__":
    ratings = [5, 4, 3, 5, 2, 4, 1, 5]
    result = positive_feedback_percentage(ratings)
    print(f"Positive Feedback: {result}%")


#program 7:
# Taxi Fare Calculation
BASE_FARE = 50
DISTANCE_RATE = 10
def calculate_fare(distance):
    return BASE_FARE + (DISTANCE_RATE * distance)
if __name__ == "__main__":
    trips = [5, 10, 3]
    total_fare = 0
    for i, distance in enumerate(trips, start=1):
        fare = calculate_fare(distance)
        total_fare += fare
        print(f"Trip {i}: ${fare}")
    print(f"Total Fare: ${total_fare}")





