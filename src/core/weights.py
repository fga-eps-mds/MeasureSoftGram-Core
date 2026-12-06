import math
from dataclasses import dataclass
from enum import Enum
from numbers import Real
from typing import Any, Iterator, List, Optional, Tuple

EXPECTED_SUM = 100
MIN_WEIGHT = 0
MAX_WEIGHT = 100
SUM_TOLERANCE = 1e-9

CHARACTERISTICS = "characteristics"
SUBCHARACTERISTICS = "subcharacteristics"
MEASURES = "measures"


class WeightErrorKind(Enum):
    SUM = "sum"
    INVALID_WEIGHT = "invalid_weight"
    EMPTY_GROUP = "empty_group"


@dataclass(frozen=True)
class WeightError:
    group_path: str
    kind: WeightErrorKind
    entity: Optional[str] = None
    value: Any = None
    total: Optional[float] = None

    @property
    def level(self) -> str:
        return self.group_path.rsplit("/", 1)[-1]


def is_valid_weight(value: Any) -> bool:
    return (
        isinstance(value, Real)
        and not isinstance(value, bool)
        and math.isfinite(value)
        and MIN_WEIGHT <= float(value) <= MAX_WEIGHT
    )


def find_weight_errors(config: dict[str, Any]) -> List[WeightError]:
    errors: List[WeightError] = []
    for group_path, items in iter_groups(config):
        errors.extend(_group_errors(group_path, items))
    return errors


def iter_groups(config: dict[str, Any]) -> Iterator[Tuple[str, List[Any]]]:
    characteristics = config.get(CHARACTERISTICS, [])
    yield CHARACTERISTICS, characteristics
    for characteristic in characteristics:
        subcharacteristics = characteristic.get(SUBCHARACTERISTICS, [])
        yield f"{characteristic['key']}/{SUBCHARACTERISTICS}", subcharacteristics
        for subcharacteristic in subcharacteristics:
            yield (
                f"{characteristic['key']}/{subcharacteristic['key']}/{MEASURES}",
                subcharacteristic.get(MEASURES, []),
            )


def _group_errors(group_path: str, items: List[Any]) -> List[WeightError]:
    if not items:
        return [WeightError(group_path, WeightErrorKind.EMPTY_GROUP)]

    invalid = [
        WeightError(
            group_path,
            WeightErrorKind.INVALID_WEIGHT,
            entity=item["key"],
            value=item.get("weight"),
        )
        for item in items
        if not is_valid_weight(item.get("weight"))
    ]
    if invalid:
        return invalid

    total = sum(item["weight"] for item in items)
    if math.isclose(total, EXPECTED_SUM, abs_tol=SUM_TOLERANCE):
        return []
    return [WeightError(group_path, WeightErrorKind.SUM, total=total)]
