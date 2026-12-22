"""Merge sort implementation with a small example."""

def merge_sort(values: list[int]) -> list[int]:
    if len(values) <= 1:
        return values.copy()

    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return merge(left, right)

def merge(left: list[int], right: list[int]) -> list[int]:
    result = []
    left_index = right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result

if __name__ == "__main__":
    numbers = [38, 27, 43, 3, 9, 82, 10]
    print("Original:", numbers)
    print("Sorted:  ", merge_sort(numbers))
