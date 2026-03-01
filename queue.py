class Queue:
    def __init__(self,size):
        self.front = 0
        self.rear = 0
        self.size = size
        self.available = size
        self.queue = [None]*size

    def enqueue(self,element):
        if self.available == 0:
            print("Queue Overflow")
        else:
            self.queue[self.rear] = element
            self.rear = (self.rear+1) % self.size
            self.available = self.available-1
    
    def dequeue(self):
        if self.available == self.size:
            print("Queue Underflow")
        else:
            self.queue[self.front] = None
            self.front = (self.front+1) % self.size
            self.available = self.available+1


    def peek(self):
        print(self.queue[self.front])

    def peekrear(self):
        print(self.queue[self.rear-1])

    def display(self):
        print(self.queue)



queue = Queue(10)
queue.enqueue(1)
queue.enqueue(3)
queue.enqueue(2)

queue.peek()
queue.peekrear()
queue.display()

queue.dequeue()
queue.peek()