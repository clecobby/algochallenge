class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def print_list(head, name="List"):
    current = head
    values = []
    while current:
        values.append(str(current.val))
        current = current.next
    print(f"{name}: {' -> '.join(values)}")

class Solution:
    def mergeTwoLists(self, list1, list2):
        print("\nStarting merge process...")
        dummy = ListNode()
        current = dummy
        
        print(f"Created dummy node as anchor",{dummy})

        print(f"Created current node as anchor",{current})
        
        while list1 and list2:
            print(f"\nComparing: list1.val={list1.val} vs list2.val={list2.val}")
            if list1.val < list2.val:
                current.next = list1
                list1 = list1.next
                print(f"Picked {current.next.val} from list1")
            else:
                current.next = list2
                list2 = list2.next
                print(f"Picked {current.next.val} from list2")
            current = current.next
            print_list(dummy.next, "Current merged list")
            
        # Attach remaining elements
        remaining = list1 if list1 else list2
        if remaining:
            print(f"\nAttaching remaining elements from {'list1' if list1 else 'list2'}")
            current.next = remaining
            
        print("\nFinal merged list:")
        print_list(dummy.next, "Result")
        return dummy.next

def main():
    # Create first linked list: 1 -> 3 -> 5
    list1 = ListNode(1)
    list1.next = ListNode(3)
    list1.next.next = ListNode(5)
    
    # Create second linked list: 2 -> 4 -> 6
    list2 = ListNode(2)
    list2.next = ListNode(4)
    list2.next.next = ListNode(6)
    
    print("Initial lists:")
    print_list(list1, "List1")
    print_list(list2, "List2")
    
    # Create Solution instance and merge lists
    solution = Solution()
    merged = solution.mergeTwoLists(list1, list2)

if __name__ == "__main__":
    main()