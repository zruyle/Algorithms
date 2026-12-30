class Stack:
    def __init__(self):
        self.items = []
    def isEmpty(self):
        return self.items == []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()
    def peek(self):
        return self.items[len(self.items)-1]
    def size(self):
        return len(self.items)

stack=Stack()
stack.push('Red')
stack.push('Green')
stack.push('Blue')
stack.push('Yellow')

print(stack.items)
'''['Red', 'Green', 'Blue', 'Yellow']'''
stack.pop()
print(stack.items)
'''['Red', 'Green', 'Blue']'''
stack.isEmpty()
# does not return '[]'
stack.pop()
print(stack.items)
'''['Red', 'Green']'''
stack.pop()
print(stack.items)
'''['Red']'''
print(stack.peek())
'''Red'''
stack.pop()
stack.isEmpty()
'''[]'''
print(stack.size())
'''0'''