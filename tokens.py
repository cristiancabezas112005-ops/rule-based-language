from dataclasses import dataclass


@dataclass
class Token:
    type: str
    value: str
    line: int
    column: int


class TokenType:
    RULE = "RULE"
    IF = "IF"
    THEN = "THEN"
    AND = "AND"

    ID = "ID"
    VALUE = "VALUE"

    COLON = "COLON"
    GT = "GT"
    LT = "LT"
    EQ = "EQ"

    EOF = "EOF"