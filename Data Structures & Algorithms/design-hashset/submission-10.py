class Node:
    def __init__(self, key, next = None):
        self.key = key
        self.next = next

class MyHashSet:

    def __init__(self):
        self.data = [Node(-1)] * (10 ** 5)
        
    def add(self, key: int) -> None:
        index = self.getIndex(key)
        head = self.data[index]
        curr = head

        while curr.next:
            if curr.next.key == key:
                return None
            curr = curr.next
        
        curr.next = Node(key)
        
    def remove(self, key: int) -> None:
        index = self.getIndex(key)
        head = self.data[index]
        curr = head

        while curr and curr.next:
            if curr.next.key == key:
                curr.next = curr.next.next
                return

            curr = curr.next
        
    def contains(self, key: int) -> bool:
        index = self.getIndex(key)
        head = self.data[index]
        curr = head

        while curr:
            if curr.key == key:
                return True
            
            curr = curr.next
        
        return False
    
    
    def getIndex(self, key: int) -> int:
        return key % len(self.data)
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)