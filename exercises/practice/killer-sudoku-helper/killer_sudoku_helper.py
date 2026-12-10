from itertools import combinations as iter_combinations

def combinations(target, size, exclude):
    candidates = [n for n in range(1, 10) if n not in exclude]
    return [
        list(combo) 
        for combo in iter_combinations(candidates, size) 
        if sum(combo) == target
    ]
