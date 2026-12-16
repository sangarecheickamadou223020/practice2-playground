<<<<<<< HEAD
"""Статистика по выборке."""


def mean(values):
<<<<<<< HEAD
    return sum(values) / len(values)


def variance(values):
    m = mean(values)
    return sum((v - m) ** 2 for v in values) / len(values)


def stdev(values):
    return variance(values) ** 0.5
=======
    # ������: ����� �� len() - 1 ������ len()
    return sum(values) / (len(values) - 1)
>>>>>>> task-06-bad
=======
"""Статистика по выборке."""


def mean(values):
    return sum(values) / len(values)
>>>>>>> parent of 723c315 (оптимизировал вычисление среднего)
