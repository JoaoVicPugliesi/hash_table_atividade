from linkedList import LinkedList

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [LinkedList() for _ in range(size)]

    def hash_function(self, key):
        return key % self.size

    def insert(self, key):
        index = self.hash_function(key)
        self.table[index].insert(key)

    def display(self):
        print("\n--- Tabela Hash ---")
        for i, linked_list in enumerate(self.table):
            print(f"[{i}]: {linked_list}")