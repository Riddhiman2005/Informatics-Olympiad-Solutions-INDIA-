def get_numerical_representation(word):
    key_mapping = {
        'abc': 2, 'def': 3, 'ghi': 4, 'jkl': 5,
        'mno': 6, 'pqrs': 7, 'tuv': 8, 'wxyz': 9
    }
    numerical_sum = 0
    for char in word:
        for key, value in key_mapping.items():
            if char in key:
                numerical_sum = numerical_sum * 10 + value
                break
    return numerical_sum

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1

if __name__ == "__main__":
    M = int(input("Enter no. of words: "))
    words = []
    for i in range(M):
        word = input(f"Enter word {i+1}: ")
        words.append(word)

    numerical_values = [get_numerical_representation(word) for word in words]
    merge_sort(numerical_values)

    max_occurrences = 0
    max_numerical_value = None
    current_value = None
    current_occurrences = 0

    for value in numerical_values:
        if value != current_value:
            current_value = value
            current_occurrences = 1
        else:
            current_occurrences += 1

        if current_occurrences > max_occurrences:
            max_occurrences = current_occurrences
            max_numerical_value = value

    print(max_numerical_value)
