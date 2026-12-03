from itertools import count

def spiral_matrix(size):
    matrix = [[0] * size for _ in range(size)]
    counter = count(1)
    top, bottom = 0, size - 1
    left, right = 0, size - 1
    
    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            matrix[top][col] = next(counter)
        top += 1

        for row in range(top, bottom + 1):
            matrix[row][right] = next(counter)
        right -= 1

        for col in range(right, left-1, -1):
            matrix[bottom][col] = next(counter)
        bottom -= 1

        for row in range(bottom, top-1, -1):
            matrix[row][left] = next(counter)
        left += 1

    return matrix
    
