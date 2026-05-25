from dataclasses import dataclass
from typing import List, Union


@dataclass
class Program:
    rules: List["Rule"]


@dataclass
class Rule:
    name: str
    condition: "Condition"
    action: "Action"


@dataclass
class Action:
    fact_name: str


class Condition:
    pass


@dataclass
class AndCondition(Condition):
    left: Condition
    right: Condition


@dataclass
class ComparisonCondition(Condition):
    identifier: str
    operator: str
    value: int


@dataclass
class FactCondition(Condition):
    identifier: str