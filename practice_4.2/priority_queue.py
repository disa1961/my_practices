# priority_queue.py
class PriorityQueue:
    def __init__(self):
        self._items = []

    def push(self, item, priority):
        self._items.append((priority, item))

    def _find_min_index(self):
        best = 0
        for i in range(1, len(self._items)):
            if self._items[i][0] < self._items[best][0]:
                best = i
        return best

    def pop(self):
        if not self._items:
            raise IndexError("очередь пуста")
        index = self._find_min_index()
        return self._items.pop(index)[1]

    def peek(self):
        if not self._items:
            raise IndexError("очередь пуста")
        index = self._find_min_index()
        return self._items[index][1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)
