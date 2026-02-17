# =====================================================
# ================= HASHING (CHAINING) =================
# =====================================================

class HashTableChaining:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]
        self.count = 0

    # Hash function
    def hash_function(self, key):
        return key % self.size

    # Insert
    def insert(self, key):
        index = self.hash_function(key)
        if key not in self.table[index]:
            self.table[index].append(key)
            self.count += 1

    # Search
    def search(self, key):
        index = self.hash_function(key)
        return key in self.table[index]

    # Delete
    def delete(self, key):
        index = self.hash_function(key)
        if key in self.table[index]:
            self.table[index].remove(key)
            self.count -= 1

    # Load Factor
    def load_factor(self):
        return self.count / self.size

    # Display
    def display(self):
        print("\nHash Table (Chaining):")
        for i in range(self.size):
            print(f"Index {i} -> {self.table[i]}")


# =====================================================
# ============== HASHING (LINEAR PROBING) ===============
# =====================================================

class HashTableLinearProbing:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
        self.count = 0

    def hash_function(self, key):
        return key % self.size

    # Insert
    def insert(self, key):
        index = self.hash_function(key)
        start = index

        while self.table[index] not in (None, "DELETED"):
            index = (index + 1) % self.size
            if index == start:
                print("Hash Table Full")
                return

        self.table[index] = key
        self.count += 1

    # Search
    def search(self, key):
        index = self.hash_function(key)
        start = index

        while self.table[index] is not None:
            if self.table[index] == key:
                return True
            index = (index + 1) % self.size
            if index == start:
                return False
        return False

    # Delete
    def delete(self, key):
        index = self.hash_function(key)
        start = index

        while self.table[index] is not None:
            if self.table[index] == key:
                self.table[index] = "DELETED"
                self.count -= 1
                return
            index = (index + 1) % self.size
            if index == start:
                return

    # Load Factor
    def load_factor(self):
        return self.count / self.size

    # Display
    def display(self):
        print("\nHash Table (Linear Probing):")
        for i in range(self.size):
            print(f"Index {i} -> {self.table[i]}")


# =====================================================
# ======================== MAIN ========================
# =====================================================

if __name__ == "__main__":

    print("====== HASHING USING CHAINING ======")
    ht_chain = HashTableChaining(7)

    for key in [10, 20, 15, 7, 22, 29]:
        ht_chain.insert(key)

    ht_chain.display()
    print("Search 15:", ht_chain.search(15))
    print("Delete 15")
    ht_chain.delete(15)
    ht_chain.display()
    print("Load Factor:", ht_chain.load_factor())

    print("\n====== HASHING USING LINEAR PROBING ======")
    ht_linear = HashTableLinearProbing(7)

    for key in [10, 20, 15, 7, 22, 29]:
        ht_linear.insert(key)

    ht_linear.display()
    print("Search 22:", ht_linear.search(22))
    print("Delete 22")
    ht_linear.delete(22)
    ht_linear.display()
    print("Load Factor:", ht_linear.load_factor())
