def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr

data = [3, 8, 15, 29, 4, 12, 33, 1, 19, 25]
sorted_data = insertion_sort(data)
print(sorted_data)