import sys, logging

def puzzle1(input):
    return

def puzzle2(input):
    return

def test():
    input = ""
    try:
        result = puzzle1(input)
        expectation = ""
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

def runInput(dayNum="01"):
    try:
        filePathStr = "../inputs/day" + dayNum + ".txt"
        file = open(filePathStr, "r")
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