def parseInput():
    with open("DayThree/input.txt", "r") as f:
        return [row.rstrip('\n') for row in f]

inputClean = parseInput()

def distance(p1, p2):
    return (p1[0] - p2[0])**2 + (p1[1] - p2[1])**2

def isSquare(p1, p2, p3, p4):
    dist2 = distance(p1, p2)
    dist3 = distance(p1, p3)
    dist4 = distance(p1, p4)

    #when length of p1-p2 and p1-p3 are same, and square of (p1-p4) = 2*(p1-p2)
    if (dist2 == dist3 and 2*dist2 == dist4):
        dist = distance(p2, p4)
        return (dist == distance(p3, p4) and dist == dist2)

    #same condition for all other combinations
    if (dist3 == dist4 and 2*dist3 == dist2):
        dist = distance(p2, p3)
        return (dist == distance(p2, p4) and dist == dist3)

    if (dist2 == dist4 and 2*dist2 == dist3):
        dist = distance(p2, p3)
        return (dist == distance(p3, p4) and dist == dist2)

def countSquareDiagonal(input):
    counter = 0
    counter2 = 0
    nbSquares = 0
    test = []
    for i in range(len(input)):
        for j in range(len(input[i])):
            if input[i][j] == '#':
                test.append((i, j))

    for i in range(len(test)):
        counter += 1
        print("iteration 1 :", counter)
        for j in range(i+1, len(test)):
            counter2 += 1
            print("iteration 2 :", counter2)
            for k in range(j+1, len(test)):
                for l in range(k+1, len(test)):
                    if isSquare(test[i], test[j], test[k], test[l]):
                        nbSquares += 1
    return nbSquares

print(countSquareDiagonal(inputClean))