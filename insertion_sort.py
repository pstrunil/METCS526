from read_check import get_input_lines

def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key

values = [int(line) for line in get_input_lines() if line.strip()]
print("Input:", *values)
insertion_sort(values)
print("Sorted:", *values)