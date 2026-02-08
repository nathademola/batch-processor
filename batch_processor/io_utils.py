def parse_transaction(line):
    """
    Parses a single transaction line.
    Returns float if valid, None if invalid.
    """
    try:
        value = float(line.strip())
    except ValueError:
        return None

    if value <= 0:
        return None

    return value


def read_transactions(path):
    """
    Reads transactions from a file and returns valid transactions.
    Raises file-level exceptions.
    """
    transactions = []

    with open(path, "r") as file:
        for line in file:
            parsed = parse_transaction(line)
            if parsed is not None:
                transactions.append(parsed)

    return transactions