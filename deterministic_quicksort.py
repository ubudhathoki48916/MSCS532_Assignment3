def partition(arr, low, high):
    # Select last element as pivot
    pivot = arr[high]

    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def deterministic_quicksort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)

        deterministic_quicksort(arr, low, pi - 1)
        deterministic_quicksort(arr, pi + 1, high)


if __name__ == "__main__":

    numbers = [29, 10, 14, 37, 13, 25, 5, 18]

    print("Original array:")
    print(numbers)

    deterministic_quicksort(numbers, 0, len(numbers)-1)

    print("\nSorted array:")
    print(numbers)