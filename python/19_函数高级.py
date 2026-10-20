


def show_info(*args, **kwargs):
    print(args)
    print(kwargs)


a = (1,2,4)
b = {"name": "wnf", "age": 12}

show_info(*a, **b)