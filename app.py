def ratio(total, parts):
    # guard kept: behaviour unchanged
    if parts == 0:
        raise ValueError("parts must be positive")
    return total / parts

def label(n):
    return "n=" + str(n)
