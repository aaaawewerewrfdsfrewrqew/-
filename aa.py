def range_sum(start, end):
    if start > end:
        start, end = end, start
    return sum(range(start, end + 1))

print("сума в діапазоні:", range_sum(25, 5))


def list_product(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result

print("дбуток елементів:", list_product([2, 3, 4]))


def find_min(numbers):
    return min(numbers)

print("мінімум у списку:", find_min([8, 3, 5, 1, 9]))


def count_primes(numbers):
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    return sum(1 for num in numbers if is_prime(num))

print("к-сть простих чисел:", count_primes([2, 3, 4, 5, 6, 7, 9, 11]))


def remove_number(lst, value):
    count = lst.count(value)
    while value in lst:
        lst.remove(value)
    return count

nums = [1, 2, 3, 2, 4, 2, 5]
print("кількість видалених", remove_number(nums, 2))
print("оновлений список", nums)


def merge_lists(list1, list2):
    return list1 + list2

print("об'єднаний список:", merge_lists([1, 2, 3], [4, 5]))


def power_list(numbers, power):
    return [num ** power for num in numbers]

print("піднесений список:", power_list([2, 3, 4], 2))