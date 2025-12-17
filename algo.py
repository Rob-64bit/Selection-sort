def selection_sort(values):
    size = len(values)

    for position in range(size):
        smallest_index = position

        for next_pos in range(position + 1, size):
            if values[next_pos] < values[smallest_index]:
                smallest_index = next_pos

        values[position], values[smallest_index] = values[smallest_index], values[position]

    return values


if __name__ == "__main__":
    data = [64, 25, 12, 22, 11]
    print(selection_sort(data))