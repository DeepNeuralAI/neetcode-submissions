class Node:
    def __init__(self, key, value, next = None):
        self.key = key
        self.value = value
        self.next = next

class MyHashMap:

    def __init__(self):
        self.data = [Node(None, None)] * (10 ** 5)
        
    def put(self, key: int, value: int) -> None:
        index = self.getIndex(key)
        curr = self.data[index]

        while curr.next:
            if curr.next.key == key:
                curr.next.value = value
                return
            curr = curr.next

        curr.next = Node(key, value)

        
    def get(self, key: int) -> int:
        index = self.getIndex(key)
        curr = self.data[index]

        while curr:
            if curr.key == key:
                return curr.value
            curr = curr.next

        return -1
        
    def remove(self, key: int) -> None:
        index = self.getIndex(key)
        curr = self.data[index]

        while curr.next:
            if curr.next.key == key:
                curr.next = curr.next.next
                return
            
            curr = curr.next


    def getIndex(self, key: int) -> int:
        return key % len(self.data)

        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)