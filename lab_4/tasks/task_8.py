def flatten_list(lst):
    i = 0
    while i < len(lst):
        if isinstance(lst[i], list):
            new_list = lst[i]
            lst[i:i+1] = flatten_list(new_list)
        else:
            i += 1
    return lst
