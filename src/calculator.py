import math

from .models import HardwareRequirements, SizingInput

from .sizing_rules import (
    BASE_DISK_GB,
    BENCHMARKS,
    COMPUTATIONAL_MULTIPLIERS,
    MIN_CPU_CORES,
    MIN_RAM_GB,
    SAFETY_MARGIN,
    TARGET_CPU_UTILIZATION,
)


class HardwareSizingCalculator:

    def calculate(
        self,
        sizing_input: SizingInput,
    ) -> HardwareRequirements:

        self._validate_input(sizing_input)

        profile = BENCHMARKS[sizing_input.transaction_type]

        multiplier = COMPUTATIONAL_MULTIPLIERS[
            sizing_input.computational_requirement
        ]

        cpu_cores = self._calculate_cpu(
            sizing_input,
            profile,
            multiplier,
        )

        ram_gb = self._calculate_ram(
            profile,
            multiplier,
        )

        disk_gb = self._calculate_disk(
            sizing_input,
            profile,
            multiplier,
        )

        return HardwareRequirements(
            cpu_cores=cpu_cores,
            ram_gb=ram_gb,
            disk_gb=disk_gb,
        )

    @staticmethod
    def _validate_input(sizing_input: SizingInput) -> None:
        if sizing_input.transactions <= 0:
            raise ValueError(
                "Number of transactions must be greater than zero."
            )

    @staticmethod
    def _calculate_cpu(
        sizing_input: SizingInput,
        profile,
        multiplier: float,
    ) -> int:

        if profile.benchmark_throughput_per_second is not None:
            baseline_throughput = (
                profile.benchmark_throughput_per_second
            )
        else:
            baseline_throughput = (
                1000 / profile.benchmark_latency_ms
            )

        workload_per_second = (
            sizing_input.transactions / 3600
        )

        adjusted_workload = (
            workload_per_second * multiplier
        )

        required_cores = (
            profile.benchmark_cores
            * adjusted_workload
            / baseline_throughput
            / TARGET_CPU_UTILIZATION
        )

        required_cores *= (1 + SAFETY_MARGIN)

        return max(
            MIN_CPU_CORES,
            math.ceil(required_cores),
        )

    @staticmethod
    def _calculate_ram(
        profile,
        multiplier: float,
    ) -> int:

        required_ram = (
            profile.benchmark_ram_gb
            * multiplier
        )

        required_ram *= (1 + SAFETY_MARGIN)

        return max(
            MIN_RAM_GB,
            math.ceil(required_ram),
        )

    @staticmethod
    def _calculate_disk(
        sizing_input: SizingInput,
        profile,
        multiplier: float,
    ) -> int:

        transaction_storage_gb = (
            sizing_input.transactions
            * profile.disk_mb_per_transaction
            / 1024
        )

        transaction_storage_gb *= multiplier

        total_disk = (
            BASE_DISK_GB
            + transaction_storage_gb
        )

        total_disk *= (1 + SAFETY_MARGIN)

        return math.ceil(total_disk)