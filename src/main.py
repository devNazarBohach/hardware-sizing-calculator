from .calculator import HardwareSizingCalculator
from .models import (
    ComputationalRequirement,
    SizingInput,
    TransactionType,
)


def choose_transaction_type() -> TransactionType:
    options = list(TransactionType)

    print("\nTransaction type:")

    for index, option in enumerate(options, start=1):
        print(f"{index}. {option.value}")

    while True:
        try:
            choice = int(input("Select: "))

            if 1 <= choice <= len(options):
                return options[choice - 1]

            print("Please select a valid option.")

        except ValueError:
            print("Please enter a number.")


def choose_computational_requirement() -> ComputationalRequirement:
    options = list(ComputationalRequirement)

    print("\nComputational requirement:")

    for index, option in enumerate(options, start=1):
        print(f"{index}. {option.value}")

    while True:
        try:
            choice = int(input("Select: "))

            if 1 <= choice <= len(options):
                return options[choice - 1]

            print("Please select a valid option.")

        except ValueError:
            print("Please enter a number.")


def read_transaction_count() -> int:
    while True:
        try:
            transactions = int(
                input("\nTransactions per hour: ")
            )

            if transactions > 0:
                return transactions

            print("Transaction count must be greater than zero.")

        except ValueError:
            print("Please enter a whole number.")


def main() -> None:
    print("=" * 45)
    print("Hardware Sizing Calculator")
    print("=" * 45)

    transactions = read_transaction_count()

    transaction_type = choose_transaction_type()

    computational_requirement = (
        choose_computational_requirement()
    )

    sizing_input = SizingInput(
        transactions=transactions,
        transaction_type=transaction_type,
        computational_requirement=computational_requirement,
    )

    calculator = HardwareSizingCalculator()

    result = calculator.calculate(sizing_input)

    print("\nRecommended hardware")
    print("-" * 45)
    print(f"CPU cores : {result.cpu_cores}")
    print(f"RAM       : {result.ram_gb} GB")
    print(f"Disk      : {result.disk_gb} GB")
    print("-" * 45)


if __name__ == "__main__":
    main()