class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.value, end=" -> ")
            current = current.next
        print("None")

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next = current.next
            current.next = prev
            prev = current
            current = next
        self.head = prev

    def sort(self):
        current = self.head
        sorted_head = None
        while current:
            next_node = current.next
            if not sorted_head or current.value < sorted_head.value:
                current.next = sorted_head
                sorted_head = current
            else:
                temp = sorted_head
                while temp.next and temp.next.value < current.value:
                    temp = temp.next
                current.next = temp.next
                temp.next = current
            current = next_node

        self.head = sorted_head


def merge_lst1(lst1, lst2):
    current = lst2.head
    while current:
        lst1.append(current.value)
        current = current.next
    current = lst1.head
    sorted_head = None
    while current:
        next_node = current.next
        if not sorted_head or current.value < sorted_head.value:
            current.next = sorted_head
            sorted_head = current
        else:
            temp = sorted_head
            while temp.next and temp.next.value < current.value:
                temp = temp.next
            current.next = temp.next
            temp.next = current
        current = next_node



def merge_lis2(l1, l2):
    tech = Node(0)
    tail = tech
    p1 = l1.head
    p2 = l2.head
    while p1 and p2:
        if p1.value <= p2.value:
            tail.next = p1
            p1 = p1.next
        else:
            tail.next = p2
            p2 = p2.next
        tail = tail.next
    tail.next = p1 if p1 else p2
    result = LinkedList()
    result.head = tech.next
    return result


lst1 = LinkedList()
lst1.append(20)
lst1.append(100)
lst1.append(30)
lst1.append(40)
lst1.append(25)
lst2 = LinkedList()
lst2.append(220)
lst2.append(1020)
lst2.append(10)
lst2.append(23)
lst2.append(29)

lst1.print_list()
lst1.sort()
lst1.print_list()
merge_lst1(lst1, lst2)
lst1.print_list()

