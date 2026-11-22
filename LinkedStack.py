class Node:
    def __init__(self, data_value, next_node):
        self.data = data_value
        self.next = next_node


class LinkedStack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, new_data):
        self.top = Node(new_data, self.top)

    def pop(self):
        if self.top is None:
            return None
        popped_item = self.top.data
        self.top = self.top.next
        return popped_item

    def peek(self):
        if self.top is None:
            return None
        return self.top.data

    def to_list(self):
        items = []
        node = self.top
        while node is not None:
            items.append(node.data)
            node = node.next
        return items