# Do not import any libraries

class ListNode:
    """
    Node class for singly linked list.
    
    Attributes:
        val  : integer value of the node
        next : reference to the next node in the list
    """
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
        
def find_middle(head):
    """
    Find the middle node of a linked list using the slow/fast pointer approach.
    
    Parameters:
        head (ListNode): Head of the linked list
    
    Returns:
        ListNode: The node before which the list should be split.
    
    Instructions:
    1. Use two pointers: slow (moves 1 step), fast (moves 2 steps).
    2. When fast reaches the end, slow will be at the middle.
    3. Return the slow pointer for splitting.
    """
    pass

def merge_sorted_lists(left, right):
    """
    Merge two sorted linked lists into one sorted list.
    
    Parameters:
        left (ListNode): Head of the first sorted list
        right (ListNode): Head of the second sorted list
    
    Returns:
        ListNode: Head of the merged sorted linked list
    
    Instructions:
    1. Create a dummy node to help build the result list.
    2. Compare nodes from both lists one by one.
    3. Attach the smaller node to the result list and move the pointer.
    4. Continue until one list is fully traversed.
    5. Attach any remaining nodes from the other list.
    """
    pass

def sortList(head):
    """
    Sort a singly linked list in ascending order using Merge Sort.
    
    Parameters:
        head (ListNode): Head node of the linked list
    
    Returns:
        ListNode: Head of the sorted linked list
    
    Instructions:
    1. Handle base cases if the list is empty or has one node; return it.
    2. Split the list into two halves using slow and fast pointers.
    3. Recursively sort each half.
    4. Merge the two sorted halves and return the merged head.
    
    Note:
    - Do not convert the list into an array or any other data structure.
    - Ensure O(n log n) time and O(1) auxiliary space.
    - Think about how to "break" the list into halves.
    """
    pass


    
def test_sort_linked_list():
    
    def build_linked_list(values):
        """Helper to convert a Python list into a linked list (for testing only)."""
        if not values:
            return None
        head = ListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        return head

    def linked_list_to_list(head):
        """Helper to convert a linked list back into a Python list (for display only)."""
        result = []
        while head:
            result.append(head.val)
            head = head.next
        return result

    # ---------- TEST 1: General Case ----------
    print("========== TEST 1: General Case ==========")
    values = [4, 2, 1, 3]
    head = build_linked_list(values)
    print("Original List:", values)
    sorted_head = sortList(head)
    print("Sorted List:", linked_list_to_list(sorted_head))
    print("----------------------------------------------------------\n")

    # ---------- TEST 2: List with Duplicates ----------
    print("========== TEST 2: List with Duplicates ==========")
    values = [4, 2, 1, 2, 3, 4, 1]
    head = build_linked_list(values)
    print("Original List:", values)
    sorted_head = sortList(head)
    print("Sorted List:", linked_list_to_list(sorted_head))
    print("----------------------------------------------------------\n")

    # ---------- TEST 3: Already Sorted ----------
    print("========== TEST 3: Already Sorted ==========")
    values = [1, 2, 3, 4, 5]
    head = build_linked_list(values)
    print("Original List:", values)
    sorted_head = sortList(head)
    print("Sorted List:", linked_list_to_list(sorted_head))
    print("----------------------------------------------------------\n")

    # ---------- TEST 4: Reverse Sorted ----------
    print("========== TEST 4: Reverse Sorted ==========")
    values = [9, 7, 5, 3, 1]
    head = build_linked_list(values)
    print("Original List:", values)
    sorted_head = sortList(head)
    print("Sorted List:", linked_list_to_list(sorted_head))
    print("----------------------------------------------------------\n")

    # ---------- TEST 5: Single Element ----------
    print("========== TEST 5: Single Element ==========")
    values = [10]
    head = build_linked_list(values)
    print("Original List:", values)
    sorted_head = sortList(head)
    print("Sorted List:", linked_list_to_list(sorted_head))
    print("----------------------------------------------------------\n")

    # ---------- TEST 6: Empty List ----------
    print("========== TEST 6: Empty List ==========")
    values = []
    head = build_linked_list(values)
    print("Original List:", values)
    sorted_head = sortList(head)
    print("Sorted List:", linked_list_to_list(sorted_head))
    print("----------------------------------------------------------\n")


# Run all tests
if __name__ == "__main__":
    test_sort_linked_list()
