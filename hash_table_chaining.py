class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    # Hash function
    def hash_function(self, key):
        return key % self.size

    # Insert key-value pair
    def insert(self, key, value):
        index = self.hash_function(key)

        # Add item to the chain
        self.table[index].append((key, value))

    # Search for a key
    def search(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                return item[1]

        return None

    # Delete a key
    def delete(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                self.table[index].remove(item)
                return True

        return False

    # Display hash table
    def display(self):
        for index, bucket in enumerate(self.table):
            print(index, ":", bucket)


if __name__ == "__main__":

    hash_table = HashTable(10)

    # Insert values
    hash_table.insert(15, "Apple")
    hash_table.insert(25, "Banana")
    hash_table.insert(35, "Orange")
    hash_table.insert(7, "Mango")

    print("Hash Table:")
    hash_table.display()

    print("\nSearch Result:")
    print(hash_table.search(25))

    print("\nDelete Result:")
    print(hash_table.delete(35))

    print("\nUpdated Hash Table:")
    hash_table.display()