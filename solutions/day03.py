import sys, logging

def puzzle1(input):
    sum = 0
    for line in input.split():
        leftIdx = 0
        rightIdx = 1
        maxRight = line[rightIdx]

        while rightIdx < len(line) - 1:
            if line[rightIdx] > line[leftIdx]:
                leftIdx = rightIdx
                maxRight = line[rightIdx + 1]
                rightIdx += 1
                continue
            if line[rightIdx] > maxRight:
                maxRight = line[rightIdx]
            rightIdx += 1

        if line[rightIdx] > maxRight:
            maxRight = line[rightIdx]
        maxPair = int(line[leftIdx] + maxRight)
        # print(str(maxPair))
        sum += maxPair
                    
    return sum

def puzzle2(input):
    sum = 0
    for line in input.split():
        answer = ""
        workingLine = line
        minimumStrLength = 12
        while minimumStrLength > 0 and len(workingLine) > minimumStrLength:
            lineSize = len(workingLine)
            maxLeftIndex = lineSize - minimumStrLength
            leftIdx = maxLeftIndex
            while leftIdx >= 0:
                if workingLine[leftIdx] >= workingLine[maxLeftIndex]:
                    maxLeftIndex = leftIdx
                leftIdx -= 1
            answer = answer + workingLine[maxLeftIndex]
            workingLine = workingLine[maxLeftIndex+1:]
            minimumStrLength -= 1
        if len(answer) < 12 and len(answer + workingLine) == 12:
            answer = answer + workingLine
        # print(answer)
        sum += int(answer)
    return sum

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
        expectation = 3121910778619
        if result == expectation:
            logging.info("puzzle 2 passed: result == %r", result)
        else:
            logging.error("puzzle 2 failed: expected %r, got %r", expectation, result)
    except Exception:
        logging.exception("puzzle 2 raised an exception")
        sys.exit(1)

def runInput():
    try:
        file = open("inputs/day03.txt", "r")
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
