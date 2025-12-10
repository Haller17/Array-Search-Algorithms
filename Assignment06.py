# Discrete Structures (CSCI 220)
# July 2024
# Assignment 6 - Array-Search Algorithms
# Andrew Haller


from random import randint
import pandas as pd
from time import time
import matplotlib.pyplot as plt
from math import sqrt


#[1] Define a function random_list(size) that  returns a sorted list of random numbers.

def random_list(n):
    arr = [0] * n
    for i in range(1, n):
        arr[i] = randint(1, 100) + arr[i - 1]
    return arr


#[2] Define a function native_search(list, key) that wraps the built-in index function

def native_search(arr, n, key):
    return arr.index(key)


# [3] Define the following functions utilizing the code from the references provided. Ensure that signatures are consistent.:
# linear_search(arr, key) - see https://www.geeksforgeeks.org/linear-search/
# binary_search_recursive(arr, key) - see https://www.geeksforgeeks.org/binary-search/
# binary_search_iterative(arr, key) - see  https://www.geeksforgeeks.org/the-ubiquitous-binary-search-set-1/
# binary_search_better(arr, key) - see  https://www.geeksforgeeks.org/the-ubiquitous-binary-search-set-1/  (down)
# binary_search_randomized(arr, key) - see  https://www.geeksforgeeks.org/randomized-binary-search-algorithm/
# ternary_search_iterative(arr, key) - https://www.geeksforgeeks.org/ternary-search/
# ternary_search_recursive(arr, key) - https://www.geeksforgeeks.org/ternary-search/
# ternary_search_randomized(arr, key) -combine ternary recursive with binary randomzied
# exponential_search(arr, key) - see https://www.geeksforgeeks.org/exponential-search/
# interpolation_search(arr, key) - https://www.geeksforgeeks.org/interpolation-search/
# jump_search(arr, key) - https://www.geeksforgeeks.org/jump-search/
# fibonacci_search(arr, key) - https://www.geeksforgeeks.org/fibonacci-search/

def linear_search(arr, n, key):
    for i in range(n):
        if arr[i] == key:
            return i
    return -1


def binary_search_iterative(arr, n, key):
    l, r = 0, n-1
    while (r - l > 1):
        m = l + (r - l) // 2
        if arr[m] <= key:
            l = m
        else:
            r = m
    if arr[l] == key:
        return l
    if arr[r] == key:
        return r
    return -1

def binary_search_recursive_r(arr, n, key, low, high):
    if high >= low:
        mid = low + (high - low) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] > key:
            return binary_search_recursive_r(arr, n, key, low, mid - 1)
        else:
            return binary_search_recursive_r(arr, n, key, mid + 1, high)
    else:
        return -1


def binary_search_recursive(arr, n, key):
    return binary_search_recursive_r(arr, n, key, 0, n - 1)


def binary_search_better_r(arr, n, key, low, high):
    while high - low > 1:
        m = low + (high - low) // 2
        if arr[m] <= key:
            low = m
        else:
            high = m
    if arr[low] == key:
        return low
    if arr[high] == key:
        return high
    return -1


def binary_search_better(arr, n, key):
    return binary_search_better_r(arr, n, key, 0, n - 1)


def binary_search_randomized(arr, n, key):
    l, r = 0, n - 1
    while l <= r:
        m = randint(l, r)
        if arr[m] == key:
            return m
        if arr[m] < key:
            l = m + 1
        else:
            r = m - 1
    return -1


def ternary_search_recursive_r(arr, n, key, l, r):
    if r >= l:
        mid1 = l + (r - l) // 3
        mid2 = r - (r - l) // 3
        if arr[mid1] == key:
            return mid1

        if arr[mid2] == key:
            return mid2

        if key < arr[mid1]:
            return ternary_search_recursive_r(arr, n, key, l, mid1 - 1)

        elif key > arr[mid2]:
            return ternary_search_recursive_r(arr, n, key, mid2 + 1, r)

        else:
            return ternary_search_recursive_r(arr, n, key, mid1 + 1, mid2 - 1)

    return -1


def ternary_search_recursive(arr, n, key):
    return ternary_search_recursive_r(arr, n, key, 0, n - 1)


def ternary_search_iterative_r(arr, n, key):
    l, r = 0, n - 1
    while l <= r:
        mid1 = l + (r - l) // 3
        mid2 = r - (r - l) // 3
        if arr[mid1] == key:
            return mid1

        if arr[mid2] == key:
            return mid2

        if key < arr[mid1]:
            r = mid1 - 1

        elif key > arr[mid2]:
            l = mid2 + 1

        else:
            l, r = mid1 + 1, mid2 - 1

    return -1


def ternary_search_iterative(arr, n, key):
    return ternary_search_recursive_r(arr, n, key, 0, n - 1)


def interpolation_search_r(arr, n, key, low, high):
    if arr[low] == arr[high]:
        if key == arr[low]:
            return low
        else:
            return -1
    if low <= high and arr[low] <= key <= arr[high]:
        pos = int(low + ((high - low) / float(arr[high] - arr[low])) * float((key - arr[low])))
        if arr[pos] == key:
            return pos
        elif arr[pos] < key:
            return interpolation_search_r(arr, n, key, pos + 1, high)
        else:
            return interpolation_search_r(arr, n, key, low, pos - 1)
    return -1


def interpolation_search_recursive(arr, n, key):
    return interpolation_search_r(arr, n, key, 0, n - 1)


def jump_search(arr, n, key):
    step = sqrt(n)
    prev = 0
    while arr[int(min(step, n) - 1)] < key:
        prev = step
        step += sqrt(n)
        if prev >= n:
            return -1
    while arr[int(prev)] < key:
        prev += 1
        if prev == min(step, n):
            return -1
    if arr[int(prev)] == key:
        return int(prev)

    return -1


def exponential_search(arr, n, key):
    if n == 0:
        return -1
    i = 1
    while i < n and arr[i] < key:
        i *= 2
    left = i // 2
    right = min(i, n - 1)
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            left = mid + 1
        else:
            right = mid - 1
    return -1


#[7] Add code to plot the timings for the algorithms. See https://www.geeksforgeeks.org/matplotlib-tutorial/


def plot_times(dict_algs, sizes, trials, algs, file_name):
    alg_num = 0
    plt.xticks([j for j in range(len(sizes))], [str(size) for size in sizes])
    for alg in algs:
        alg_num += 1
        d = dict_algs[alg.__name__]
        x_axis = [j + 0.05 * alg_num for j in range(len(sizes))]
        y_axis = [d[i] for i in sizes]
        plt.bar(x_axis, y_axis, width=0.05, alpha=0.75, label=alg.__name__)
    plt.legend()
    plt.title("Runtime of Algorithms")
    plt.xlabel("Size of elements")
    plt.ylabel(f"Time for {trials} trials (ms)")
    plt.savefig(file_name)
    plt.show()


# [8] Add code to print the timings in a table

def print_times(dict_algs):
    pd.set_option("display.max_rows", 500)
    pd.set_option("display.max_columns", 500)
    pd.set_option("display.width", 1000)
    df = pd.DataFrame.from_dict(dict_algs).T
    print(df)


# Use this code as a starting point for running the searches:

def run_algs(algs, sizes, trials):
    dict_algs = {}
    for alg in algs:
        dict_algs[alg.__name__] = {}
    for size in sizes:
        for alg in algs:
            dict_algs[alg.__name__][size] = 0
        for trial in range(1, trials + 1):
            arr = random_list(size)
            idx = randint(0, size - 1)
            key = arr[idx]
            for alg in algs:
                start_time = time()
                idx_found = alg(arr, size, key)
                end_time = time()
                if idx_found != idx:
                    print(alg.__name__, "wrong index found", idx, idx_found, arr)
                net_time = end_time - start_time
                dict_algs[alg.__name__][size] += 1000 * net_time
    return dict_algs


def main():
    sizes = [10, 100, 1000, 10000]
    # searches = [native_search, linear_search, binary_search, interpolation_search, etc.]
    searches = [native_search, linear_search, binary_search_iterative, binary_search_recursive, binary_search_better,
                binary_search_randomized, ternary_search_iterative, ternary_search_recursive,
                interpolation_search_recursive, jump_search, exponential_search]
    trials = 1000
    dict_searches = run_algs(searches, sizes, trials)
    print_times(dict_searches)
    plot_times(dict_searches, sizes, trials, searches, "Assignment06.png")


if __name__ == '__main__':
    main()
