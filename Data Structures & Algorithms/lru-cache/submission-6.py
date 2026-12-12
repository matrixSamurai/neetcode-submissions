class Node:

    def __init__(self,key = None, val = None, prev = None, nxt = None):

        self.key = key
        self.val = val
        self.prev = prev
        self.nxt = nxt

class LRUCache:

    def __init__(self, capacity: int):

        self.capacity = capacity

        self.nodeMap = {}

        self.head = Node()
        self.tail = Node()

        self.head.nxt = self.tail
        self.tail.prev = self.head

    
    def removeNode(self, node : Node):

        node.prev.nxt = node.nxt
        node.nxt.prev = node.prev
    
    def insertAtHead(self, node : Node):

        self.head.nxt.prev = node
        node.nxt = self.head.nxt
        self.head.nxt = node
        node.prev = self.head
    

    def get(self, key: int) -> int:

        if key in self.nodeMap:

            self.removeNode(self.nodeMap[key])

            self.insertAtHead(self.nodeMap[key])

            return self.nodeMap[key].val
        
        return -1

    def put(self, key: int, value: int) -> None:

        if key in self.nodeMap:

            self.nodeMap[key].val = value

            self.removeNode(self.nodeMap[key])


            self.insertAtHead(self.nodeMap[key])

            return 
        
        node = Node(key, value)
        self.nodeMap[key] = node
        self.insertAtHead(node)


        if len(self.nodeMap) > self.capacity:

            tailNode = self.tail.prev

            self.removeNode(tailNode)

            del self.nodeMap[tailNode.key]
        
