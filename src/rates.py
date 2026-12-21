RATES = {"q2": 1.04}


def rate(quarter):
    return RATES.get(quarter, 1.0)
