import timeit


def measure_algorithm(
    algorithm,
    text,
    pattern,
    repeats=5,
    number=10
):

    timer = timeit.Timer(
        lambda: algorithm(text, pattern)
    )

    results = timer.repeat(
        repeat=repeats,
        number=number
    )

    return min(results) / number