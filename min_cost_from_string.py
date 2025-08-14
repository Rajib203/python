def min_cost_to_form_string(N, substrings, main_string):
    # Initialize DP array with infinity
    main_len = len(main_string)
    dp = [float('inf')] * (main_len + 1)
    dp[0] = 0  # Base case: no cost to form an empty string

    # Iterate over every position in the main string
    for i in range(1, main_len + 1):
        for sub, cost in substrings:
            sub_len = len(sub)
            if i >= sub_len and main_string[i - sub_len:i] == sub:
                dp[i] = min(dp[i], dp[i - sub_len] + cost)

    # If dp[main_len] is infinity, it means it's impossible to form the string
    return dp[main_len] if dp[main_len] != float('inf') else "Impossible"

# Input processing
N = int(input())  # Number of substrings
substrings = []
for _ in range(N):
    sub, cost = input().split()
    substrings.append((sub, int(cost)))
main_string = input().strip()

# Solve the problem and output the result
result = min_cost_to_form_string(N, substrings, main_string)
print(result)
