# Do not import any libraries
def minTimeToSpread(grid):
    """
    Simulate contamination spread using Breadth-First Search (BFS).

    Parameters:
        grid (list of lists): 2D grid containing 0 (empty), 1 (healthy), and 2 (contaminated).

    Returns:
        int: Minimum minutes required for all healthy cells to become contaminated,
             or -1 if impossible.

    Instructions:
    1. Handle edge cases such as empty grid.
    2. Identify all initially contaminated cells (value 2) to begin BFS traversal.
    3. For each contaminated cell, check its valid neighbouring cells (up, down, left, right).
    4. Simulate the spread level by level, tracking the total time taken.
    5. After the traversal, check if any healthy cells remain.
    6. Return the total minutes if successful; otherwise, return -1.
    """
    pass
    
    
# ------------------------------------------
# Test Function
# ------------------------------------------

def test_minTimeToSpread():
    """

    Test the contamination spread simulation across multiple scenarios.

    Each test prints the grid, expected outcome, and the actual function output.

    """
    print("========== TEST 1: General Case ==========")
    grid1 = [
        [2, 1, 0, 2, 1],
        [1, 0, 1, 2, 1],
        [1, 0, 0, 2, 1]
    ]
    print("Initial Grid:")
    for row in grid1:
        print(row)
    print("Expected Output: 2")
    print("Your Output:", minTimeToSpread(grid1))
    print("----------------------------------------------------------\n")

    print("========== TEST 2: All Contaminated Initially ==========")
    grid2 = [
        [2, 2, 2],
        [2, 2, 2]
    ]
    print("Initial Grid:")
    for row in grid2:
        print(row)
    print("Expected Output: 0")
    print("Your Output:", minTimeToSpread(grid2))
    print("----------------------------------------------------------\n")

    print("========== TEST 3: Isolated Healthy Cells ==========")
    grid3 = [
        [2, 0, 1],
        [0, 0, 0],
        [1, 0, 2]
    ]
    print("Initial Grid:")
    for row in grid3:
        print(row)
    print("Expected Output: -1")
    print("Your Output:", minTimeToSpread(grid3))
    print("----------------------------------------------------------\n")

    print("========== TEST 4: Single Healthy Cell Next to Contaminated ==========")
    grid4 = [
        [2, 1]
    ]
    print("Initial Grid:")
    for row in grid4:
        print(row)
    print("Expected Output: 1")
    print("Your Output:", minTimeToSpread(grid4))
    print("----------------------------------------------------------\n")

    print("========== TEST 5: Empty Grid ==========")
    grid5 = []
    print("Initial Grid:", grid5)
    print("Expected Output: 0")
    print("Your Output:", minTimeToSpread(grid5))
    print("----------------------------------------------------------\n")


test_minTimeToSpread()
