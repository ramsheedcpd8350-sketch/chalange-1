# Custom Stack Implementation
class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0


# Function to check if brackets are balanced
def is_balanced(expression):
    stack = Stack()

    # Mapping for matching brackets
    bracket_pairs = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        # Process only bracket characters
        if char in "({[":
            stack.push(char)
        elif char in ")}]":
            # If closing bracket appears when stack is empty
            if stack.is_empty():
                return False
            top = stack.pop()
            if top != bracket_pairs[char]:
                return False  # Mismatched pair

    # In the end, stack must be empty
    return stack.is_empty()


# Main Program
if __name__ == "__main__":
    expression = input("Enter a string with brackets: ")

    if is_balanced(expression):
        print("Balanced")
    else:
        print("Not Balanced")
