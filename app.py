def ratio(total, parts):
    if parts == 0:
        raise ValueError("parts must be positive")
    return total / parts

def average(values, count):
    return values / count
