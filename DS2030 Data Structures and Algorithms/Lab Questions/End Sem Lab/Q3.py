# Instructions:
# Implement the Quick Sort algorithm to sort file sizes (in MB)
# in ascending order, then compute the median file size and display
# the largest 'k' files.
#
# You must implement the following functions as specified below.
# Do NOT use built-in sorting functions or external libraries.
# ------------------------------------------------------------

def partition(arr, low, high):
    """
    Partition the array around a pivot element.

    Expected Behaviour:
    - Choose the last element as the pivot.
    - Place all elements smaller than the pivot to its left.
    - Place all elements greater than or equal to the pivot to its right.
    - Return the final index position of the pivot.
    """
    pass


def quick_sort(arr, low, high):
    """
    Perform Quick Sort recursively on the array.

    Expected Behaviour:
    - Use partition() to divide the array.
    - Recursively sort the two halves.
    - The sort should be done in ascending order.
    """
    pass


def find_median(arr):
    """
    Compute and return the median file size from the sorted array.

    Expected Behaviour:
    - If the number of elements is odd, return the middle element.
    - If even, return the average of the two middle elements.
    - Handle empty or single-element lists appropriately.
    """
    pass


def display_largest_files(arr, k):
    """
    Display the 'k' largest file sizes from the sorted array.

    Expected Behaviour:
    - Print the 'k' largest file sizes in descending order.
    - Handle cases where k is greater than the number of files.
    """
    pass
   
   
# ------------------------------------------------------------
# Test Function
# ------------------------------------------------------------

def test_file_storage_optimizer():
    print("========== TEST 1: General Case ==========")
    files = [450, 1200, 230, 980, 560, 1300, 760, 310]
    print(f"Original file sizes: {files}")

    quick_sort(files, 0, len(files) - 1)
    print(f"Files sorted by size (ascending): {files}")

    median = find_median(files)
    print(f"Median file size: {median}")

    print("Top 3 largest files:")
    display_largest_files(files, 3)
    print("----------------------------------------------------------\n")


    print("========== TEST 2: Files with Duplicate Sizes ==========")
    files = [400, 800, 400, 1200, 800, 1600, 400]
    print(f"Original file sizes: {files}")

    quick_sort(files, 0, len(files) - 1)
    print(f"Files sorted by size (ascending): {files}")

    median = find_median(files)
    print(f"Median file size: {median}")

    print("Top 2 largest files:")
    display_largest_files(files, 2)
    print("----------------------------------------------------------\n")


    print("========== TEST 3: Single File ==========")
    files = [750]
    print(f"Original file sizes: {files}")

    quick_sort(files, 0, len(files) - 1)
    print(f"Files sorted by size (ascending): {files}")

    median = find_median(files)
    print(f"Median file size: {median}")

    print("Top 1 largest file:")
    display_largest_files(files, 1)
    print("----------------------------------------------------------\n")


    print("========== TEST 4: Empty List ==========")
    files = []
    print(f"Original file sizes: {files}")

    quick_sort(files, 0, len(files) - 1)
    print(f"Files sorted by size (ascending): {files}")

    median = find_median(files)
    print(f"Median file size: {median}")

    print("Top 2 largest files:")
    display_largest_files(files, 2)
    print("----------------------------------------------------------\n")


    print("========== TEST 5: k Larger Than List Size ==========")
    files = [150, 500, 300]
    print(f"Original file sizes: {files}")

    quick_sort(files, 0, len(files) - 1)
    print(f"Files sorted by size (ascending): {files}")

    median = find_median(files)
    print(f"Median file size: {median}")

    print("Top 5 largest files (k > len(list)):")
    display_largest_files(files, 5)
    print("----------------------------------------------------------\n")


# Run the test
if __name__ == "__main__":
    test_file_storage_optimizer()
    
