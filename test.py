import random
import subprocess

def generate_test_case(filename, num_segments, mode="normal"):
    with open(filename, "w") as f:
        for _ in range(num_segments):
            start = random.randint(0, 10000)
            duration = random.randint(5, 20)
            end = start + duration

            if mode == "low":
                score = random.randint(1, 3)
            elif mode == "high":
                score = random.randint(7, 10)
            elif mode == "overflow":
                score = random.randint(5, 10)
            elif mode == "overlap":
                start = random.randint(0, 500)
                end = start + random.randint(10, 20)
                score = random.randint(5, 10)
            else:
                score = random.randint(1, 10)

            f.write(f"{start} {end} {score}\n")

def run_cpp():
    subprocess.run(["g++", "highlight.cpp", "-o", "highlight"])
    subprocess.run(["./highlight"])

def validate_output():
    total_duration = 0
    segments = []

    with open("output.txt", "r") as f:
        lines = f.readlines()

    for line in lines:
        if "TOTAL_DURATION" in line:
            total_duration = int(line.split()[1])
        else:
            s, e = map(int, line.split())
            segments.append((s, e))

    segments.sort()
    for i in range(len(segments)-1):
        if segments[i][1] > segments[i+1][0]:
            return False, "Overlap detected"

    if not (600 <= total_duration <= 900):
        return False, f"Invalid duration: {total_duration}"

    return True, f"Valid output. Duration = {total_duration}"

def run_tests():
    test_cases = [
        ("low_activity.txt", 50, "low"),
        ("high_activity.txt", 200, "high"),
        ("overflow.txt", 500, "overflow"),
        ("overlap.txt", 150, "overlap"),
    ]

    for file, num, mode in test_cases:
        print(f"\nRunning {mode} test...")
        generate_test_case("input.txt", num, mode)
        run_cpp()
        result, message = validate_output()
        print(message)

if __name__ == "__main__":
    run_tests()
