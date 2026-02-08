import argparse
import logging

from io_utils import read_transactions
from calculations import (
    calculate_total,
    calculate_average,
    calculate_largest
)


def main():
  parser = argparse.ArgumentParser(
    description="Batch Transaction Processor"
    )
  parser.add_argument("path", help="Path to transactions CSV")
  args = parser.parse_args()

  try:
    transactions = read_transactions(args.path)
  except FileNotFoundError:
    logging.error("File not found")
    return
  except PermissionError:
    logging.error("Permission denied")
    return

  if not transactions:
    logging.error("No valid transactions found")
    return

  report = {
    "total": calculate_total(transactions),
    "average": calculate_average(transactions),
    "largest": calculate_largest(transactions),
    }

  print("Transaction Report")
  print("------------------")
  for key, value in report.items(): print(f"{key.capitalize()}: {value}")


if __name__ == "__main__":
  logging.basicConfig(
    filename="app.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )
  main()