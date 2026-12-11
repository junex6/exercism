def annotate(garden):
    if not garden:
        return []

    num_rows = len(garden)
    num_cols = len(garden[0])

    if any(len(row) != num_cols or any(cell not in {" ", "*"} for cell in row) for row in garden):
        raise ValueError("The board is invalid with current input.")

    grid = [list(row) for row in garden]
        
    def _count_adj_flowers(row, col):
        flowers = 0
        
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                nr, nc = row + dr, col + dc
                if 0 <= nr < num_rows and 0 <= nc < num_cols and grid[nr][nc] == "*":
                    flowers += 1
        
        return flowers
    
    for r in range(num_rows):
        for c in range(num_cols):
            if grid[r][c] == " ":
                adj_flowers = _count_adj_flowers(r, c)
                if adj_flowers > 0:
                    grid[r][c] = str(adj_flowers)

    return ["".join(row) for row in grid]
