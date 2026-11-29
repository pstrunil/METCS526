from read_check import get_input_lines

base = 10
def digitSort(a, exp):
    count = [0]*base
    for x in a:
        count[(x//exp)% base] += 1
    for d in range(1, base):
        count[d] += count[d- 1]
    output = [0]*len(a)
    for x in reversed(a):
        d = (x//exp)%base
        count[d] -= 1
        output[count[d]] = x
    return output

def radix_sort(a):
    if not a:
        return a
    largest = a[0]
    for x in a:
        if x > largest:
            largest = x
    exp = 1
    while largest//exp > 0:
        a = digitSort(a, exp)
        exp *= base
    return a

values = [int(line) for line in get_input_lines() if line.strip()]
print("Input:", *values)
print("Sorted:", *radix_sort(values))