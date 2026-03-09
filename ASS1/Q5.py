def largest_k_evens(x,k):
    evens = []
    for num in x:
       if type(num) == int and num % 2 == 0 and type(num) != bool:
          evens.append(num)

    largest = []
    numbers_get = min(len(evens), k)
    for _ in range(numbers_get):
        max_val = max(evens)
        largest.append(max_val)
        evens.remove(max_val)
    result = sorted(largest)
    return result
print(largest_k_evens([0.0],3))