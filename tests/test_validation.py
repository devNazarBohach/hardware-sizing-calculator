import pytest

from src.calculator import HardwareSizingCalculator
from src.models import (
    ComputationalRequirement,
    SizingInput,
    TransactionType,
)


def test_zero_transactions_are_rejected():
    calculator = HardwareSizingCalculator()

    sizing_input = SizingInput(
        transactions=0,
        transaction_type=TransactionType.FACE_IDENTIFICATION,
        computational_requirement=ComputationalRequirement.NORMAL,
    )

    with pytest.raises(ValueError):
        calculator.calculate(sizing_input)


def test_negative_transactions_are_rejected():
    calculator = HardwareSizingCalculator()

    sizing_input = SizingInput(
        transactions=-100,
        transaction_type=TransactionType.FACE_IDENTIFICATION,
        computational_requirement=ComputationalRequirement.NORMAL,
    )

    with pytest.raises(ValueError):
        calculator.calculate(sizing_input)