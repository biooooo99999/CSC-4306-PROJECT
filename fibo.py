import time

# --- 1. Recursive Approach (Inefficient) ---
def fib_recursive(n):
    """
    Calculates the nth Fibonacci number using a naive recursive approach.
    Inefficient due to redundant computations.
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_recursive(n - 1) + fib_recursive(n - 2)

# --- 2. Memoization Approach (Top-down Dynamic Programming) ---
def fib_memoization(n, memo=None):
    """
    Calculates the nth Fibonacci number using memoization (top-down DP).
    Stores results of subproblems to avoid redundant computations.
    """
    if memo is None:
        memo = {} # Initialize memoization dictionary

    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # If the result is already in memo, return it directly
    if n in memo:
        return memo[n]
    
    # Compute and store the result in memo
    result = fib_memoization(n - 1, memo) + fib_memoization(n - 2, memo)
    memo[n] = result
    return result

# --- 3. Tabulation Approach (Bottom-up Dynamic Programming) ---
def fib_tabulation(n):
    """
    Calculates the nth Fibonacci number using tabulation (bottom-up DP).
    Builds up the solution iteratively from base cases.
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # Create a table (array) to store Fibonacci numbers up to n
    dp = [0] * (n + 1)
    dp[1] = 1 # Base case: F(1) = 1

    # Fill the table iteratively
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
        
    return dp[n]

# --- 4. Iterative Approach (Most Efficient for typical use) ---
def fib_iterative(n):
    """
    Calculates the nth Fibonacci number using an iterative approach.
    Uses constant extra space and is highly efficient.
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1 # Initialize F(0) and F(1)
    
    # Iterate n-1 times to reach F(n)
    for _ in range(2, n + 1):
        next_fib = a + b
        a = b
        b = next_fib
        
    return b

# --- Example Usage and Performance Comparison ---
if __name__ == "__main__":
    test_n = 35 # A moderate number to show performance differences

    print(f"Calculating Fibonacci({test_n}):\n")

    # Recursive
    start_time = time.perf_counter()
    result_rec = fib_recursive(test_n)
    end_time = time.perf_counter()
    print(f"Recursive: F({test_n}) = {result_rec}, Time: {end_time - start_time:.6f} seconds")

    # Memoization
    start_time = time.perf_counter()
    result_memo = fib_memoization(test_n)
    end_time = time.perf_counter()
    print(f"Memoization: F({test_n}) = {result_memo}, Time: {end_time - start_time:.6f} seconds")

    # Tabulation
    start_time = time.perf_counter()
    result_tab = fib_tabulation(test_n)
    end_time = time.perf_counter()
    print(f"Tabulation: F({test_n}) = {result_tab}, Time: {end_time - start_time:.6f} seconds")

    # Iterative
    start_time = time.perf_counter()
    result_iter = fib_iterative(test_n)
    end_time = time.perf_counter()
    print(f"Iterative: F({test_n}) = {result_iter}, Time: {end_time - start_time:.6f} seconds")

    print("\n--- Explanation ---")
    print("1. Recursive: Recomputes the same values many times (e.g., fib(3) is calculated multiple times for fib(5)).")
    print("   Time Complexity: O(2^n) - Exponential growth.")
    print("   Space Complexity: O(n) - Due to recursion stack depth.")

    print("\n2. Memoization (Top-down DP):")
    print("   - It's still recursive, but it stores the result of each fib(k) call in a 'memo' (dictionary/array).")
    print("   - Before computing fib(k), it checks if the result is already in 'memo'. If so, it returns the stored value.")
    print("   - This avoids redundant computations, turning exponential into linear time.")
    print("   Time Complexity: O(n) - Each fib(k) is computed only once.")
    print("   Space Complexity: O(n) - For the memoization table and recursion stack.")

    print("\n3. Tabulation (Bottom-up DP):")
    print("   - Builds a table (array `dp`) starting from the base cases (F(0), F(1)).")
    print("   - Iteratively calculates F(2), F(3), ..., up to F(n) by using previously computed values in the table.")
    print("   - Avoids recursion overhead entirely.")
    print("   Time Complexity: O(n) - Single loop from 2 to n.")
    print("   Space Complexity: O(n) - For the DP table.")

    print("\n4. Iterative:")
    print("   - Similar to tabulation but optimizes space by only keeping track of the last two Fibonacci numbers needed.")
    print("   - Uses two variables (a, b) to represent F(i-2) and F(i-1) respectively, then calculates F(i).")
    print("   - This is generally the most efficient approach for typical use cases due to constant space and no recursion overhead.")
    print("   Time Complexity: O(n) - Single loop from 2 to n.")
    print("   Space Complexity: O(1) - Constant extra space, regardless of n.")