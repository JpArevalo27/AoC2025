import sys, logging


def test():
    input = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""
    try:
        result = puzzle1(input)
        if result == 3:
            logging.info("calculatePassword1 passed: result == %r", result)
        else:
            logging.error("calculatePassword1 failed: expected %r, got %r", 3, result)
    except Exception:
        logging.exception("calculatePassword1 raised an exception")
        sys.exit(1)
    try:
        result = puzzle2(input)
        if result == 6:
            logging.info("calculatePassword2 passed: result == %r", result)
        else:
            logging.error("calculatePassword2 failed: expected %r, got %r", 6, result)
    except Exception:
        logging.exception("calculatePassword2 raised an exception")
        sys.exit(1)

def runInput():
    try:
        file = open("../inputs/day01.txt", "r")
        input = file.read()
        # print(input)
        print("password1 is " + str(puzzle1(input)))
        print("password2 is " + str(puzzle2(input)))
        file.close()
    except Exception:
        logging.exception("File reading failed")



def puzzle1(input):
    dialLocation = 50
    lines = input.split('\n')
    count = 0
    for line in lines:
        if line[0] == 'R':
            dialLocation += int(line[1:])
        elif line[0] == 'L':
            dialLocation -= int(line[1:])
        dialLocation = dialLocation % 100
        if dialLocation == 0:
            count += 1
    return count

def puzzle2(input):
    dialLocation = 50
    oldDialLocation = 0
    lines = input.split('\n')
    count = 0
    for line in lines:
        distance = int(line[1:])
        if distance // 100 > 0:
            count += distance // 100
            distance = distance % 100
        oldDialLocation = dialLocation
        if line[0] == 'R':
            dialLocation += distance
        elif line[0] == 'L':
            dialLocation -= distance
        
        if oldDialLocation != 0 and dialLocation < 0:
            count += 1          
        elif dialLocation > 100:
            count += 1
        dialLocation = dialLocation % 100
        if dialLocation == 0:
            count += 1

    return count



if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    test()
    runInput()