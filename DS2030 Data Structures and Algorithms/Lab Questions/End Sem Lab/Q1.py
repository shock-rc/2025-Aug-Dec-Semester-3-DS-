def min_transformation_cost(dims):
    """
    Compute the minimum computational cost of performing
    a sequence of data transformations using Dynamic Programming.

    Parameters:
        dims (list): List of dataset dimensions [p0, p1, p2, ..., pn]
                     where each transformation Ti changes data
                     from p[i-1] to p[i].

    Returns:
        dp (2D list): The DP cost table showing intermediate results
        min_cost (int): The minimum computational cost

    Instructions:
    - Create and initialize a DP table to store subproblem costs.
    - Use an appropriate nested loop structure to fill the table.
    - Compute the minimum cost for multiplying transformations
      in different possible orders.
   
    """
    pass


def print_dp_table(dp):
    """
    Display the DP cost table in a formatted way.

    Example:
        [   0,  1500,  4500 ]
        [   -,     0,  9000 ]
        [   -,     -,     0 ]

    Instructions:
    - Print the 2D DP table row by row.
    - Replace entries below the diagonal with '-' for clarity.
    - Align columns neatly for better readability.
    """
    pass
    
def test_min_transformation_cost():
    """

    Test min_transformation_cost() with multiple dimension sets.
    Covers:
    - Basic chain (3 matrices)
    - Longer chain
    - Edge case (single matrix)
    - Identical dimensions

    """

    print("========== TEST 1: Basic 3-Transformation Chain ==========")
    dims1 = [10, 30, 5, 60]
    print("Transformation dimensions:", dims1)
    dp1, min_cost1 = min_transformation_cost(dims1)
    print("\nDP Cost Table:")
    print_dp_table(dp1)
    print("\nMinimum computational cost:", min_cost1)
    print("----------------------------------------------------------\n")

    print("========== TEST 2: Longer Transformation Chain ==========")
    dims2 = [5, 10, 3, 12, 5, 50, 6]
    print("Transformation dimensions:", dims2)
    dp2, min_cost2 = min_transformation_cost(dims2)
    print("\nDP Cost Table:")
    print_dp_table(dp2)
    print("\nMinimum computational cost:", min_cost2)
    print("----------------------------------------------------------\n")

    print("========== TEST 3: Single Matrix ==========")
    dims3 = [10, 20]
    print("Transformation dimensions:", dims3)
    dp3, min_cost3 = min_transformation_cost(dims3)
    print("\nDP Cost Table:")
    print_dp_table(dp3)
    print("\nMinimum computational cost:", min_cost3)
    print("----------------------------------------------------------\n")

    print("========== TEST 4: Identical Dimensions ==========")
    dims4 = [10, 10, 10, 10]
    print("Transformation dimensions:", dims4)
    dp4, min_cost4 = min_transformation_cost(dims4)
    print("\nDP Cost Table:")
    print_dp_table(dp4)
    print("\nMinimum computational cost:", min_cost4)
    print("----------------------------------------------------------\n")


# ------------------------------------------------------------
# Main Execution
# ------------------------------------------------------------
if __name__ == "__main__":
    test_min_transformation_cost()
