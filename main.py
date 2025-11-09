dict_for_stack = {
    '(':')',
    '[':']',
    '{':'}'
    }

list_to_check = [
    '(((([{}]))))',
    '[([])((([[[]]])))]{()}',
    '{{[()]}}',
    '}{}',
    '{{[(])]}}',
    '[[{())}]'
]


class Stack:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            item = self.items[-1]
            self.items.__delitem__(-1)
            return item

    def peek(self):
        if not self.is_empty():
            return self.items[-1]

    def size(self):
        return len(self.items)


def sequence_balance_check(sequence):
    if len(sequence) % 2 != 0:
        return 'Несбалансированно'
    stack = Stack()
    for symbol in sequence:
        if symbol in dict_for_stack:
            stack.push(symbol)
        else:
            if stack.is_empty():
                return 'Несбалансированно'
            elif dict_for_stack.get(stack.peek()) == symbol:
                stack.pop()
            else:
                return 'Несбалансированно'
    if not stack.is_empty():
        return 'Несбалансированно'
    else:
        return 'Cбалансированно'




if __name__ == '__main__':
    for examples in list_to_check:
        print(sequence_balance_check(examples))