import math


def parseInput():
    with open("DayThree/input.txt", "r") as f:
        return [row.rstrip('\n') for row in f]

inputClean = parseInput()
def countSquare(input):
    counter = -1
    nbSquares = 0
    for row in input:
        counter += 1
        test = []
        for i in range(len(row)):
            if row[i] == '#' or row[i] == 1:
                test.append(i)
        for i in range(len(test)):
            for j in range(i+1, len(test)):
                distance = test[j] -test[i]
                #print(test[i])
                try:
                    # print(inputClean[test[i]][counter + distance])
                    if input[counter + distance][test[i]] == '#' and input[counter + distance][test[j]] == '#':
                        nbSquares += 1
                    # Me lazy
                    if input[counter + distance][test[i]] == 1 and input[counter + distance][test[j]] == 1:
                        nbSquares += 1
                except IndexError:
                    pass
    return nbSquares

#print(countSquare(inputClean))
#me stupid not works
def rotateMatrix(mat):
    m, n = len(mat), len(mat[0])
    row, col = 0, 0
    
    while row < m and col < n:
        if row + 1 == m or col + 1 == n:
            break
        
        prev = mat[row + 1][col]

        # Move elements of the first row
        for i in range(col, n):
            curr = mat[row][i]
            mat[row][i] = prev
            prev = curr
        row += 1

        # Move elements of the last column
        for i in range(row, m):
            curr = mat[i][n - 1]
            mat[i][n - 1] = prev
            prev = curr
        n -= 1

        # Move elements of the last row
        if row < m:
            for i in range(n - 1, col - 1, -1):
                curr = mat[m - 1][i]
                mat[m - 1][i] = prev
                prev = curr
        m -= 1

        # Move elements of the first column
        if col < n:
            for i in range(m - 1, row - 1, -1):
                curr = mat[i][col]
                mat[i][col] = prev
                prev = curr
        col += 1
    return mat

def translateMatrix(input):
    newInput = [[0]*len(input[0]) for _ in range(len(input))]
    for i in range(len(input)):
        for j in range(len(input[i])):
            if input[i][j] == '.':
                newInput[i][j] = 0
            elif input[i][j] == '#':
                newInput[i][j] = 1
    return newInput

def countAllSquareAllRotation(input):
    totalSquares = 0
    intInput = translateMatrix(input)
    print(len(intInput))
    print(len(intInput[0]))
    for i in range(len(intInput) -1 + len(intInput[0]) -1):
        totalSquares += countSquare(intInput)
        intInput = rotateMatrix(intInput)
    print(totalSquares/2)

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
    counter = -1
    nbSquares = 0
    test = []
    for i in range(len(input)):
        for j in range(len(input[i])):
            if input[i][j] == '#':
                test.append((i, j))

    print(len(test))
    for i in range(len(test)):
        for j in range(i+1, len(test)):
            for k in range(j+1, len(test)):
                for l in range(k+1, len(test)):
                    if isSquare(test[i], test[j], test[k], test[l]):
                        nbSquares += 1
    return nbSquares

def countSquareDiagonalTest2(input):
    counter = -1
    nbSquares = 0
    test = []
    print(len(input))
    print(len(input[0]))
    for i in range(len(input)):
        for j in range(len(input[i])):
            if input[i][j] == '#':
                test.append((i, j))

    print(len(test))
    for i in range(len(test)):
        for j in range(i+1, len(test)):
            if (test[i][1] > test[j][1]):
                p1 = test[j]
                p2 = test[i]
            else:
                p1 = test[i]
                p2 = test[j]
            dy, dx = p2[0] - p1[0], p2[1] - p1[1]
            slope = dy/dx if dx != 0 else 0
            dist = math.sqrt(distance(p1, p2))
            halfwayPoint = ((slope * dist / 2) + p1[0], (p1[1] + p2[1]) /2)

            nx = -dy / dist
            ny = dx / dist

            p3 = (int(halfwayPoint[0] + ny * dist /2),
                int(halfwayPoint[1] + nx * dist /2))

            p4 = (int(halfwayPoint[0] - ny * dist /2),
                int(halfwayPoint[1] - nx * dist /2))
            
            try:
                if input[p3[0]][p3[1]] == '#' and input[p4[0]][p4[1]] == '#':
                    nbSquares += 1
            except (IndexError, TypeError):
                pass
    return nbSquares

print(countSquareDiagonal(inputClean))