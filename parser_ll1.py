from tokens import TokenType
from errors import ParserError
from ast_nodes import (
    Program,
    Rule,
    Action,
    AndCondition,
    ComparisonCondition,
    FactCondition,
)


class ParserLL1:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def parse(self):
        rules = self._parse_rule_list()
        self._consume(TokenType.EOF, "Expected end of file")
        return Program(rules)

    def _parse_rule_list(self):
        rules = []

        while self._current().type == TokenType.RULE:
            rule = self._parse_rule()
            rules.append(rule)

        return rules

    def _parse_rule(self):
        self._consume(TokenType.RULE, "Expected 'rule'")

        rule_name_token = self._consume(TokenType.ID, "Expected rule identifier")
        rule_name = rule_name_token.value

        self._consume(TokenType.COLON, "Expected ':' after rule identifier")
        self._consume(TokenType.IF, "Expected 'if' after ':'")

        condition = self._parse_condition()

        self._consume(TokenType.THEN, "Expected 'then' after condition")

        action = self._parse_action()

        return Rule(rule_name, condition, action)

    def _parse_condition(self):
        # Cond → Atom CondTail
        atom = self._parse_atom()
        return self._parse_cond_tail(atom)

    def _parse_cond_tail(self, left):
        # CondTail → AND Atom CondTail | ε
        if self._current().type == TokenType.AND:
            self._advance()
            right = self._parse_atom()
            combined = AndCondition(left, right)
            return self._parse_cond_tail(combined)

        return left

    def _parse_atom(self):
        # Atom → id AtomTail
        identifier_token = self._consume(TokenType.ID, "Expected identifier")
        identifier = identifier_token.value
        return self._parse_atom_tail(identifier)

    def _parse_atom_tail(self, identifier):
        # AtomTail → RelOp value | ε
        if self._current().type in [TokenType.GT, TokenType.LT, TokenType.EQ]:
            operator = self._parse_relop()
            value_token = self._consume(TokenType.VALUE, "Expected integer value")
            value = int(value_token.value)
            return ComparisonCondition(identifier, operator, value)

        return FactCondition(identifier)

    def _parse_relop(self):
        current_token = self._current()

        if current_token.type == TokenType.GT:
            self._advance()
            return ">"

        if current_token.type == TokenType.LT:
            self._advance()
            return "<"

        if current_token.type == TokenType.EQ:
            self._advance()
            return "="

        raise self._error("Expected relational operator >, < or =")

    def _parse_action(self):
        action_token = self._consume(TokenType.ID, "Expected action identifier")
        return Action(action_token.value)

    def _consume(self, expected_type, message):
        current_token = self._current()

        if current_token.type == expected_type:
            self._advance()
            return current_token

        raise self._error(message)

    def _advance(self):
        if not self._is_at_end():
            self.position += 1

    def _current(self):
        return self.tokens[self.position]

    def _is_at_end(self):
        return self._current().type == TokenType.EOF

    def _error(self, message):
        token = self._current()
        return ParserError(
            f"{message} at line {token.line}, column {token.column}. Found: {token.type}('{token.value}')"
        )