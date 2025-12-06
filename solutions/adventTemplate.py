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
        print("puzzle 1 answer is: " + str(puzzle1(input)))
        print("puzzle 2 answer is: " + str(puzzle2(input)))
        file.close()
    except Exception:
        logging.exception("File reading failed")



if __name__ == "__main__":
    class ColoredFormatter(logging.Formatter):
        COLORS = {"INFO": "\033[32m", "ERROR": "\033[31m"}
        RESET = "\033[0m"
        def format(self, record):
            lvl = record.levelname
            color = self.COLORS.get(lvl, "")
            if color:
                record.levelname = f"{color}{lvl}{self.RESET}"
            return super().format(record)

    handler = logging.StreamHandler()
    handler.setFormatter(ColoredFormatter("%(levelname)s: %(message)s"))
    logger = logging.getLogger()
    logger.handlers = []
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    test()
    runInput()