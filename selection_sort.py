def selection_sort(items, key=None):
    if key is None:
        key = lambda item: item

    result = list(items)
    for i in range(len(result) - 1):
        index_smallest = i
        for j in range(i + 1, len(result)):
            if key(result[j]) < key(result[index_smallest]):
                index_smallest = j

        temp = result[i]
        result[i] = result[index_smallest]
        result[index_smallest] = temp

    return result

def by_rank(prospects):
    return selection_sort(prospects, key=lambda p: (-p.score, p.name.lower()))

def by_name(prospects):
    return selection_sort(prospects, key=lambda p: p.name.lower())

def by_position(prospects):
    return selection_sort(prospects, key=lambda p: (p.position, p.name.lower()))

def by_forty_time(prospects):
    return selection_sort(prospects, key=lambda p: (p.forty_time is None, p.forty_time or 0, p.name.lower()))