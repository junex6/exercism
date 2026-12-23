def rows(row_count):
    if row_count < 0:
        raise ValueError("number of rows is negative")
    if row_count == 0:
        return []
    if row_count == 1:
        return [[1]]

    # recursive method
    triangle = rows(row_count - 1)
    prev = triangle[-1]
    curr = [1] + [a + b for a, b in zip(prev, prev[1:])] + [1]
    return [*triangle, curr]

    # # non-recursive method
    # triangle = [[1]]
    
    # for _ in range(row_count - 1):
    #     prev = triangle[-1]
    #     curr = [1] + [a + b for a, b in zip(prev, prev[1:])] + [1]
    #     triangle.append(curr)

    # return triangle
