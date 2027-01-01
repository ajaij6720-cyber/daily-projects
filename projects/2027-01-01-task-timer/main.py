import time

def timer():
    print("Task Timer")
    seconds = int(input("Enter duration in seconds: "))
    print(f"Timer started for {seconds} seconds...")
    time.sleep(seconds)
    print("Time's up!")

if __name__ == "__main__":
    timer()
