stack = []
stack.append(1)
stack.append(2)
stack.append(3)
print("stack after push operation: ", stack)
print("current top element: ", stack)
stack.pop()
print("current position after pop: ",stack)
stack.pop()
print("new element after pop: ", stack)
stack.pop()
print("new position after pop: ", stack)
stack.append(5)
print("Is the stack empty?: ", len(stack) == 0)


# a class stack 
class Stack:
    def __init__(self):

#line 3 a storage list has been created to store your items
        self.items =[]

        # line 4  create a stack object and store it in variable stack

        stack = Stack()

        # since we now have a stack object we create multiple independent stack object
        stack_1 = Stack()
        stack_2 = Stack()