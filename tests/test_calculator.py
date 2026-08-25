import pytest

from src.calculator import HardwareSizingCalculator
from src.models import (
    ComputationalRequirement,
    SizingInput,
    TransactionType,
)


def test_higher_computational_requirement_needs_more_cpu():
    calculator = HardwareSizingCalculator()

    normal_input = SizingInput(
        transactions=1000,
        transaction_type=TransactionType.FACE_IDENTIFICATION,
        computational_requirement=ComputationalRequirement.NORMAL,
    )

    high_input = SizingInput(
        transactions=1000,
        transaction_type=TransactionType.FACE_IDENTIFICATION,
        computational_requirement=ComputationalRequirement.VERY_HIGH,
    )

    normal_result = calculator.calculate(normal_input)
    high_result = calculator.calculate(high_input)

    assert high_result.cpu_cores >= normal_result.cpu_cores


def test_more_transactions_do_not_require_less_cpu():
    calculator = HardwareSizingCalculator()

    smaller_input = SizingInput(
        transactions=1000,
        transaction_type=TransactionType.FACE_IDENTIFICATION,
        computational_requirement=ComputationalRequirement.NORMAL,
    )

    larger_input = SizingInput(
        transactions=10000,
        transaction_type=TransactionType.FACE_IDENTIFICATION,
        computational_requirement=ComputationalRequirement.NORMAL,
    )

    smaller_result = calculator.calculate(smaller_input)
    larger_result = calculator.calculate(larger_input)

    assert larger_result.cpu_cores >= smaller_result.cpu_cores
    assert larger_result.disk_gb >= smaller_result.disk_gb


def test_identity_verification_uses_its_published_throughput_profile():
    calculator = HardwareSizingCalculator()

    sizing_input = SizingInput(
        transactions=3600,
        transaction_type=TransactionType.IDENTITY_VERIFICATION,
        computational_requirement=ComputationalRequirement.NORMAL,
    )

    result = calculator.calculate(sizing_input)

    assert result.cpu_cores >= 2
    assert result.ram_gb >= 16