import sys

def calculate_speed(distance, time):
    if time <= 0:
        raise ValueError("Time must be greater than zero.")
    return distance / time

def main():
    # This checks if Jenkins passed arguments
    if len(sys.argv) == 3:
        distance = float(sys.argv[1])
        time = float(sys.argv[2])
    else:
        # This is only used when YOU run on your local PC
        distance = float(input("Enter distance traveled (in km): "))
        time = float(input("Enter time taken (in hours): "))

    speed = calculate_speed(distance, time)
    print("Speed:", speed)

if __name__ == "__main__":
    main()
