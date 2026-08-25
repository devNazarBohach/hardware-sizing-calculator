from dataclasses import dataclass

from .models import (
    ComputationalRequirement,
    TransactionType
)

@dataclass(frozen=True) 
class BenchmarkProfile:
    benchmark_cores: int
    benchmark_ram_gb: float
    benchmark_latency_ms: float | None
    benchmark_throughput_per_second: float | None
    disk_mb_per_transaction: float


# Public benchmark reference    
BENCHMARKS = {
    TransactionType.FACE_IDENTIFICATION: BenchmarkProfile(
        benchmark_cores=4,
        benchmark_ram_gb=1,
        benchmark_latency_ms=12,
        benchmark_throughput_per_second=None,
        disk_mb_per_transaction=0.10,
    ),

    TransactionType.FINGERPRINT_IDENTIFICATION: BenchmarkProfile(
        benchmark_cores=4,
        benchmark_ram_gb=1,
        benchmark_latency_ms=105,
        benchmark_throughput_per_second=None,
        disk_mb_per_transaction=0.05,
    ),

    TransactionType.FACE_PROCESSING: BenchmarkProfile(
        benchmark_cores=4,
        benchmark_ram_gb=1,
        benchmark_latency_ms=650,
        benchmark_throughput_per_second=None,
        disk_mb_per_transaction=0.50,
    ),

    TransactionType.IDENTITY_VERIFICATION: BenchmarkProfile(
        benchmark_cores=8,
        benchmark_ram_gb=16,
        benchmark_latency_ms=5005,
        benchmark_throughput_per_second=0.50,
        disk_mb_per_transaction=5.0,
    ),
}

COMPUTATIONAL_MULTIPLIERS = {
    ComputationalRequirement.NORMAL: 1.0,
    ComputationalRequirement.HIGH: 1.5,
    ComputationalRequirement.VERY_HIGH: 2.0,
}


TARGET_CPU_UTILIZATION = 0.70
SAFETY_MARGIN = 0.25
MIN_CPU_CORES = 2
MIN_RAM_GB = 1
BASE_DISK_GB = 10