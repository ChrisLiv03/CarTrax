import random
import time

timestamp = 0.0

def generate_line():
    global timestamp

    pid = random.choice(["0C", "0D", "05", "11","5C"])

    # Random request
    request = f"{timestamp:08.3f} 7DF 8 02 01 {pid} 00 00 00 00 00"
    timestamp += 0.020

    # Random response bytes
    if pid == "0C":
        value = random.randint(700, 6500) * 4
        a, b = (value >> 8) & 0xFF, value & 0xFF
        response = f"04 41 0C {a:02X} {b:02X} 00 00 00"

    else:
        values = {
            "0D": [random.randint(0, 160)],
            "05": [random.randint(65, 130)],
            "11": [random.randint(0, 255)],
            "5C": [random.randint(80, 140)]
        }
        response = f"03 41 {pid} {values[pid][0]:02X} 00 00 00 00"

    response_line = f"{timestamp:08.3f} 7E8 8 {response}"
    timestamp += 0.020

    return request + "\n" + response_line

with open("data/cayman_cap.txt", "w") as file:
    while True:
        file.write(generate_line() + "\n")
        file.flush()
        time.sleep(0.1)
