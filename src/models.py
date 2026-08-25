from dataclasses import dataclass
from enum import Enum


class ComputationalRequirement(Enum):
    NORMAL = "normal"
    HIGH = "high"
    VERY_HIGH = "very_high"



class TransactionType(Enum):
    FACE_IDENTIFICATION = "face_identification"
    FINGERPRINT_IDENTIFICATION = "fingerprint_identification"
    FACE_PROCESSING = "face_processing"
    IDENTITY_VERIFICATION = "identity_verification"


@dataclass(frozen=True)
class SizingInput:
    transactions: int
    transaction_type: TransactionType
    computational_requirement: ComputationalRequirement


@dataclass(frozen=True)
class HardwareRequirements:
    cpu_cores: int
    ram_gb: int
    disk_gb: int