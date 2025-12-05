import sys, logging

def test():
    input = """987654321111111
811111111111119
234234234234278
818181911112111"""
    try:
        result = puzzle1(input)
        expectation = 357
        if result == expectation:
            logging.info("puzzle 1 passed: result == %r", result)
        else:
            logging.error("puzzle 1 failed: expected %r, got %r", expectation, result)
    except Exception:
        logging.exception("puzzle 1 raised an exception")
        sys.exit(1)
    try:
        result = puzzle2(input)
        expectation = ""
        if result == expectation:
            logging.info("puzzle 2 passed: result == %r", result)
        else:
            logging.error("puzzle 2 failed: expected %r, got %r", expectation, result)
    except Exception:
        logging.exception("puzzle 2 raised an exception")
        sys.exit(1)

def runInput():
    try:
        file = open("../inputs/day03.txt", "r")
        input = file.read()
        # print(input)
        print("puzzle 1 answer is " + str(puzzle1(input)))
        print("puzzle 2 is " + str(puzzle2(input)))
        file.close()
    except Exception:
        logging.exception("File reading failed")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    test()
    runInput()


def puzzle1(input):
    sum = 0
    for line in input.split():
        leftIdx = 0
        rightIdx = leftIdx
        
    return sum

def puzzle2(input):
    return