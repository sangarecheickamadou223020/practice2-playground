"""–°—Ç–∞—Ç–∏—Å—Ç–∏–∫–∞ –ø–æ –≤—ã–±–æ—Ä–∫–µ."""


def mean(values):
<<<<<<< HEAD
    return sum(values) / len(values)


def variance(values):
    m = mean(values)
    return sum((v - m) ** 2 for v in values) / len(values)


def stdev(values):
    return variance(values) ** 0.5
=======
    # Œÿ»¡ ¿: ‰ÂÎËÏ Ì‡ len() - 1 ‚ÏÂÒÚÓ len()
    return sum(values) / (len(values) - 1)
>>>>>>> task-06-bad
