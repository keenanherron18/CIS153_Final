class Maxheap:
    def __init__(self):
        self.heap_list = []

    def get_length(self):
        return len(self.heap_list)

    def peek(self):
        if self.get_length() == 0:
            return None
        return self.heap_list[0]

    def percolate_up(self, node_index):
        while node_index > 0:
            parent_index = (node_index - 1) // 2
            
            if self.heap_list[node_index].score <= self.heap_list[parent_index].score:
                return
            else:
                temp = self.heap_list[node_index]
                self.heap_list[node_index] = self.heap_list[parent_index]
                self.heap_list[parent_index] = temp
                node_index = parent_index

    def percolate_down(self, node_index):
        child_index = 2 * node_index + 1
        value = self.heap_list[node_index].score
        heap_size = len(self.heap_list)
        
        while child_index < heap_size:
            max_value = value
            max_index = -1
            for i in range(min(2, heap_size - child_index)):
                if self.heap_list[i + child_index].score > max_value:
                    max_value = self.heap_list[i + child_index].score
                    max_index = i + child_index

            if max_value == value:
                return
            else:
                temp = self.heap_list[node_index]
                self.heap_list[node_index] = self.heap_list[max_index]
                self.heap_list[max_index] = temp

                node_index = max_index
                child_index = 2 * node_index + 1

    def insert(self, prospect):
        self.heap_list.append(prospect)
        self.percolate_up(len(self.heap_list) - 1)

    def remove(self):
        if self.get_length() == 0:
            return None

        max_prospect = self.heap_list[0]
        replace_prospect = self.heap_list.pop()
        if len(self.heap_list) > 0:
            self.heap_list[0] = replace_prospect
            self.percolate_down(0)

        return max_prospect