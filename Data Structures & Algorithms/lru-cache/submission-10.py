class Node:

    def __init__(self,key=0,val=0,next=None,prev=None):
        self.val = val
        self.key = key
        self.next = next
        self.prev = prev
    

class LRUCache:

    def __init__(self, capacity: int):
        left,right = Node(0,0), Node(0,0)
        self.size = capacity
        self.left = left
        self.right = right
        self.left.next = right
        self.right.prev = left
        self.hmap = {}
    
    def remove(self,node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
        


    def insert(self,node):
        prev = self.right.prev
        nxt = self.right
        prev.next = node

        self.right.prev = node

        node.next = self.right
        node.prev = prev
        

    def get(self, key: int) -> int:

        if key not in self.hmap:
            return -1
        self.remove(self.hmap[key])
        self.insert(self.hmap[key])
        return self.hmap[key].val

    def put(self, key: int, value: int) -> None:

        if key in self.hmap:
            self.remove(self.hmap[key])

        mru = self.hmap[key] = Node(key,value,self.right,self.right.prev)
        self.insert(self.hmap[key])
        
        if len(self.hmap) > self.size:
            lru = self.left.next
            self.remove(lru)
            del self.hmap[lru.key]
        
        
        return
    

        
