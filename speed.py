# speed.py
# Program to calculate Speed

def calculate_speed(distance, time):
    if time <= 0:
        raise ValueError("Time must be greater than zero.")
    return distance / time

try:
    print("=== Speed Calculator ===")
    distance = float(input("Enter the distance traveled (in km): "))
    time = float(input("Enter the time taken (in hours): "))

    speed = calculate_speed(distance, time)

    print("\n--- Results ---")
    print(f"Distance traveled: {distance} km")
    print(f"Time taken: {time} hours")
    print(f"Speed = {speed} km/h")

except ValueError:
    print("Invalid input! Please enter numeric values and time > 0.")
