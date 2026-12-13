from collections import defaultdict

class Node:

    def __init__(self,key = None, val = None, prev = None, nxt = None):

        self.key = key
        self.val = val
        self.prev = prev
        self.nxt = nxt
        self.freq = 1

class DoublyLinkedList:

    def __init__(self):

        self.head = Node()
        self.tail = Node()

        self.head.nxt = self.tail
        self.tail.prev = self.head
    
    def removeNode(self, node):

        node.nxt.prev = node.prev
        node.prev.nxt = node.nxt
    
    def insertAtHead(self, node):

        self.head.nxt.prev = node
        node.nxt = self.head.nxt
        self.head.nxt = node
        node.prev = self.head
    
    def isEmpty(self):

        return self.head.nxt == self.tail
    

class LFUCache:

    def __init__(self, capacity: int):

        self.capacity = capacity

        self.nodeMap = {}

        self.freqMap = defaultdict(DoublyLinkedList)

        self.minFreq = 0
    
    def updateFrequency(self, node):

        oldFreq = node.freq

        self.freqMap[oldFreq].removeNode(node)

        if self.freqMap[oldFreq].isEmpty():

            del self.freqMap[oldFreq]

            if self.minFreq == oldFreq:
                self.minFreq += 1

        node.freq += 1

        self.freqMap[node.freq].insertAtHead(node)


    def get(self, key: int) -> int:

        if key in self.nodeMap:

            self.updateFrequency(self.nodeMap[key])

            return self.nodeMap[key].val

        return -1
        

    def put(self, key: int, value: int) -> None:

        if self.capacity == 0:
            return 
        
        if key in self.nodeMap:

            node = self.nodeMap[key]

            node.val = value

            self.updateFrequency(node)

            return
        
        ## Important point is, first you check the capacity and evic 
        ## and then you insert the new node

        if self.capacity == len(self.nodeMap):

            ll = self.freqMap[self.minFreq]

            tailNode = ll.tail.prev

            ll.removeNode(tailNode)

            del self.nodeMap[tailNode.key]

            if ll.isEmpty():
                del self.freqMap[self.minFreq]
            
        
        node = Node(key, value)

        self.nodeMap[key] = node

        self.freqMap[1].insertAtHead(node)

        self.minFreq = 1

        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)