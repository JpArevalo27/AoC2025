import sys, logging

def puzzle1(input):
    # convert number ranges to strings
    # split strings in half, check if two halves are equal
    # check if odd length strings must be checked. I believe the answer is no
    ranges = input.split(",")
    sum = 0
    for rang in ranges:
        lowerBound, upperBound = map(int, rang.split('-', 1))
        for n in range(lowerBound, upperBound + 1):
            if len(str(n)) % 2 != 0:
                continue
            numStr = str(n)
            strLength = len(numStr)
            firstHalf = numStr[strLength//2:]
            secondHalf = numStr[:strLength//2]
            if firstHalf == secondHalf:
                sum += n

    return sum

def puzzle2(input):
    sum = 0
    ranges = input.split(",")
    for rang in ranges:
        lowerBound, upperBound = map(int, rang.split('-', 1))
        for n in range(lowerBound, upperBound + 1):
            numStr = str(n)
            halfStrLength = len(numStr)//2
            for subStrSize in range(halfStrLength, 0, -1):
                # substrings = [numStr[x:x+subStrSize] for x in range(0, len(numStr), subStrSize)]
                if len(numStr) % subStrSize != 0:
                    continue
                substrings = []
                for x in range(0, len(numStr), subStrSize):
                    substrings.append(numStr[x:x+subStrSize])
                
                isGood = True
                for i in range(len(substrings)-1):
                    if substrings[i] != substrings[i+1]:
                        isGood = False
                        break
                if isGood:
                    sum += n
                    break
    return sum

def printRangeLength(input):
    ranges = input.split(",")
    for rang in ranges:
        lowerBound, upperBound = map(int, rang.split('-', 1))
        print(str(upperBound - lowerBound))

def test():
    input = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"""    
    try:
        result = puzzle1(input)
        expectation = 1227775554
        if result == expectation:
            logging.info("puzzle 1 passed: result == %r", result)
        else:
            logging.error("puzzle 1 failed: expected %r, got %r", expectation, result)
    except Exception:
        logging.exception("puzzle 1 raised an exception")
        sys.exit(1)
    try:
        result = puzzle2(input)
        expectation = 4174379265
        if result == expectation:
            logging.info("puzzle 2 passed: result == %r", result)
        else:
            logging.error("puzzle 2 failed: expected %r, got %r", expectation, result)
    except Exception:
        logging.exception("puzzle 2 raised an exception")
        sys.exit(1)

def runInput():
    try:
        file = open("../inputs/day02.txt", "r")
        input = file.read()
        # print(input)
        print("puzzle1 answer is " + str(puzzle1(input)))
        print("puzzle2 is " + str(puzzle2(input)))
        file.close()
    except Exception:
        logging.exception("File reading failed")



if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    test()
    runInput()
    # printRangeLength("11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124")
    # file = open("day2Input.txt", "r")
    # input = file.read()
    # printRangeLength(input)