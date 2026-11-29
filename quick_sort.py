from read_check import get_input_lines

def partition(a, low, high):
    pivot = a[high]
    i = low
    for j in range(low, high):
        if a[j] < pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[high] = a[high], a[i]
    return i

def quick_sort(a, low, high):
    if low < high:
        p = partition(a, low, high)
        quick_sort(a, low, p - 1)
        quick_sort(a, p + 1, high)

values = [int(line) for line in get_input_lines() if line.strip()]
print("Input:", *values)
quick_sort(values, 0, len(values) - 1)
print("Sorted:", *values)