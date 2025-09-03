class stack:
    def __init__(self):
        self.stack = [ ]

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return "Stack is empty"
        

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return "Stack is empty"
        
    def is_empty(self):
        return len(self.stack) == 0


    
s = stack()    
s.push(10)
s.push(20)
s.push(30)
s.push(40)
print("Top element:-",s.peek())
print("Pop",s.pop())
print("Pop",s.pop())
print("Is stack is empty? :-",s.is_empty())
print("Pop",s.pop())
print("Pop",s.pop())
print("Pop",s.pop())
print("Is stack is empty? :-",s.is_empty())
    



        

    



            