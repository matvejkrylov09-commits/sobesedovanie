class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def size(self):
        return len(self.items)


def check_balance(brackets):
    stack = Stack()
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for symbol in brackets:
        if symbol in '([{':
            stack.push(symbol)
        elif symbol in ')]}':
            if stack.is_empty():
                return 'Несбалансированно'
            top = stack.pop()
            if top != pairs[symbol]:
                return 'Несбалансированно'

    if stack.is_empty():
        return 'Сбалансированно'
    return 'Несбалансированно'


brackets = input()
print(check_balance(brackets))