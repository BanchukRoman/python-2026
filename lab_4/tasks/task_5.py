def group_by_length(lst):
    dict_string = {}

    for string in lst:
        if string is not None and string != '':
            if len(string) not in dict_string:
                dict_string[len(string)] = []
            dict_string[len(string)].append(string)

    return dict_string

list1 = ['abcd', 'efg', 'people', 'mnop']
res_dict = group_by_length(list1)
for key, value in res_dict.items():
    print(key, value)