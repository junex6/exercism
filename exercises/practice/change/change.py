def find_fewest_coins(coins: list[int], target: int) -> list[int]:
    if target < 0:
        raise ValueError("target can't be negative")
    
    # Initialize DP list for minimum coin counts
    # Use float('inf') to represent amounts that cannot be made
    dp = [float('inf')] * (target + 1)
    dp[0] = 0
    
    # List to store the last coin used to reach each amount
    # -1 is a placeholder meaning "no coin recorded yet"
    last_coin = [-1] * (target + 1)

    for a in range(1, target + 1):
        for coin in coins:
            # If the coin fit into "a" and
            # if fewest coin needed for the remaining amount+1
            # is smaller than the best answer we already have for "a"
            # Note: infinity if impossible
            if a - coin >= 0 and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1
                last_coin[a] = coin

    # If the target amount cannot be reached
    if dp[target] == float('inf'):
        raise ValueError("can't make target with given coins")

    # Backtrack from the target amount to reconstruct the list of coins
    result = []
    curr = target
    while curr > 0:
        coin = last_coin[curr]
        result.append(coin)
        curr -= coin

    return result
