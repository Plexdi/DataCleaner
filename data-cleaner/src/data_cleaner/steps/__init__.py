from .whitespace import Whitespace
from .missing import FillMissing
from .value_parser import ValueParser

STEP_REGISTRY = {
    "trim_whitespace": Whitespace,
    "handle_missing": FillMissing,
    "parse_value": ValueParser,
}