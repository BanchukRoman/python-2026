def divide_elements(divider, *args):
    if isinstance(divider, bool) or not isinstance(divider, (int, float)):
        raise TypeError("Делитель должен быть числом")
    if divider == 0:
        raise ValueError("Делитель не должен быть равен 0 ")

    return [arg / divider for arg in args]
