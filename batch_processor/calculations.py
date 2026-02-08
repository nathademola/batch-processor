def calculate_total(transactions):
    return sum(transactions)


def calculate_average(transactions):
    return sum(transactions) / len(transactions) if transactions else None


def calculate_largest(transactions):
    return max(transactions) if transactions else None
    
