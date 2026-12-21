class ListNode:
    def __init__(self, val):
        self.prev = None
        self.val = val
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None 
        self.size = 0

    def addAtHead(self, val: int) -> None:
        if self.size == 0 :
            self.head = self.tail = ListNode(val)
            self.size = 1
        else:
            node = ListNode(val)
            node.next = self.head
            self.head.prev = node 
            self.head = node 
            self.size += 1

    def addAtTail(self, val: int) -> None:
        if self.size == 0:
            self.head = self.tail = ListNode(val)
            self.size = 1
        else:
            node = ListNode(val)
            node.prev = self.tail
            self.tail.next = node 
            self.tail = node
            self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if 0 <= index <= self.size:
            if index == 0:
                self.addAtHead(val)
            elif index == self.size: 
                self.addAtTail(val)
            else: 
                i = 0
                pointer = self.head
                while i != index - 1:
                    pointer = pointer.next
                    i += 1
                
                node = ListNode(val)
                node.next = pointer.next
                node.prev = pointer
                pointer.next = node
                node.next.prev = node
                self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if 0 <= index <= self.size - 1:
            if index == 0:
                if self.size == 1:
                    self.head = self.tail = None
                    self.size = 0
                else:
                    pointer = self.head 
                    pointer.next.prev = None
                    self.head = pointer.next
                    self.head.prev = None
                    self.size -= 1

            elif index == self.size - 1:
                pointer = self.tail
                self.tail = pointer.prev
                self.tail.next = None
                pointer.prev = None
                self.size -= 1
            
            else:
                i = 0
                pointer = self.head
                while i != index - 1:
                    pointer = pointer.next
                    i += 1
                
                pointer.next = pointer.next.next
                pointer.next.prev = pointer
                self.size -= 1

    
    def get(self, index: int) -> int:
        if 0 <= index <= self.size - 1:
            if index == 0:
                return self.head.val
            else:
                i = 0
                pointer = self.head
                while i != index:
                    pointer = pointer.next
                    i += 1
                return pointer.val

        else:
            return -1                


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)