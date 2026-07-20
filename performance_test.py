import random
import time

from randomized_quicksort import randomized_quicksort
from deterministic_quicksort import deterministic_quicksort
from hash_table_chaining import HashTable


# Generate random dataset
def generate_data(size):
    return [random.randint(1, 100000) for _ in range(size)]


# Test QuickSort performance
def test_quicksort(size):

    data = generate_data(size)

    # Randomized QuickSort
    random_data = data.copy()

    start = time.time()
    randomized_quicksort(random_data, 0, len(random_data)-1)
    random_time = time.time() - start


    # Deterministic QuickSort
    deterministic_data = data.copy()

    start = time.time()
    deterministic_quicksort(
        deterministic_data,
        0,
        len(deterministic_data)-1
    )
    deterministic_time = time.time() - start


    return random_time, deterministic_time



# Test Hash Table performance
def test_hash_table(size):

    hash_table = HashTable(size * 2)

    data = generate_data(size)


    start = time.time()

    for number in data:
        hash_table.insert(number, number)

    insert_time = time.time() - start


    start = time.time()

    for number in data:
        hash_table.search(number)

    search_time = time.time() - start


    return insert_time, search_time



if __name__ == "__main__":

    dataset_sizes = [1000, 5000, 10000]


    print("Algorithm Performance Comparison")
    print("--------------------------------")


    for size in dataset_sizes:

        print("\nDataset Size:", size)


        quick_random, quick_deterministic = test_quicksort(size)

        print(
            "Randomized QuickSort Time:",
            round(quick_random, 6),
            "seconds"
        )

        print(
            "Deterministic QuickSort Time:",
            round(quick_deterministic, 6),
            "seconds"
        )


        insert, search = test_hash_table(size)

        print(
            "Hash Table Insert Time:",
            round(insert, 6),
            "seconds"
        )

        print(
            "Hash Table Search Time:",
            round(search, 6),
            "seconds"
        )