def compress_string(string):
    if not string:
        return ""

    parts = []
    count = 1

    for i in range(1, len(string)):
        if string[i] == string[i - 1]:
            count += 1
        else:
            parts.append(f"{string[i - 1]}{count}")
            count = 1
    parts.append(f"{string[-1]}{count}")
    result = "".join(parts)

    if len(string) >= len(result):
        return result
    else:
        return string

