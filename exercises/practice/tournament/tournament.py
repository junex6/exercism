def tally(rows):
    results = {}

    def _apply(team, outcome):
        stats = results.setdefault(team, [0,0,0,0,0])
        stats[0] += 1
        if outcome == "win":
            stats[1] += 1
            stats[4] += 3
        elif outcome == "loss":
            stats[3] += 1
        elif outcome == "draw":
            stats[2] += 1
            stats[4] += 1
        
    for row in rows:
        team_a, team_b, outcome = row.split(";")
        if outcome == "win":
            _apply(team_a, "win")
            _apply(team_b, "loss")
        elif outcome == "loss":
            _apply(team_a, "loss")
            _apply(team_b, "win")
        elif outcome == "draw":
            _apply(team_a, "draw")
            _apply(team_b, "draw")

    sorted_results = sorted(results.items(), key=lambda item: (-item[1][4], item[0]))
    
    table = [f"{'Team':<30} | {'MP':>2} | {'W':>2} | {'D':>2} | {'L':>2} | {'P':>2}"]    
    for team, stats in sorted_results:
        table.append(
            f"{team:<30} | {stats[0]:>2} | {stats[1]:>2} | {stats[2]:>2} | {stats[3]:>2} | {stats[4]:>2}"
        )

    return table
