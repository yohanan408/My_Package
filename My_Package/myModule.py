def top_n(items, n):
    """Return the top n items in an array in desc order

    Args:
        items (array): list or array-like object
        n (int): num of items to return

    Returns:
        array: top n items, in desc order

    Egs:
        >>>top_n([8, 6, 3, 2])
        [8, 6, 3]
    """
    for i in range(n):
        for j in range(len(items)- 1- i):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]

    # top 2 items
    top_n = items[-n:]


    # return in descending order
    return top_n[::-1]

top_n([9, 5, 3, 7], 2)