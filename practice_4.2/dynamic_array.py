# dynamic_array.py
class DynamicArray:
    def __init__(self):
        self._capacity = 4
        self._data = [None] * self._capacity
        self._size = 0

    @property
    def capacity(self):
        return self._capacity

    def _grow(self):
        self._capacity *= 2
        new_data = [None] * self._capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data

    def append(self, item):
        if self._size == self._capacity:
            self._grow()
        self._data[self._size] = item
        self._size += 1

    def pop(self):
        if self._size == 0:
            raise IndexError("массив пуст")
        item = self._data[self._size - 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return item

    def __getitem__(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("индекс вне диапазона")
        return self._data[index]

    def __setitem__(self, index, value):
        if index < 0 or index >= self._size:
            raise IndexError("индекс вне диапазона")
        self._data[index] = value

    def __len__(self):
        return self._size
