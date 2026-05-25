from tokens import Token, TokenType
from errors import LexerError


class Lexer:
    def __init__(self, source_code: str):
        self.source_code = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens = []

    def tokenize(self):
        while not self._is_at_end():
            current_char = self._peek()

            if current_char.isspace():
                self._consume_whitespace()

            elif current_char.isalpha():
                self._tokenize_identifier_or_keyword()

            elif current_char.isdigit():
                self._tokenize_number()

            elif current_char == ":":
                self._add_token(TokenType.COLON, current_char)
                self._advance()

            elif current_char == ">":
                self._add_token(TokenType.GT, current_char)
                self._advance()

            elif current_char == "<":
                self._add_token(TokenType.LT, current_char)
                self._advance()

            elif current_char == "=":
                self._add_token(TokenType.EQ, current_char)
                self._advance()

            else:
                raise LexerError(
                    f"Unexpected character '{current_char}' at line {self.line}, column {self.column}"
                )

        self.tokens.append(Token(TokenType.EOF, "", self.line, self.column))
        return self.tokens

    def _tokenize_identifier_or_keyword(self):
        start_line = self.line
        start_column = self.column
        text = ""

        while not self._is_at_end() and (
            self._peek().isalpha()
            or self._peek().isdigit()
            or self._peek() == "_"
        ):
            text += self._advance()

        keywords = {
            "rule": TokenType.RULE,
            "if": TokenType.IF,
            "then": TokenType.THEN,
            "AND": TokenType.AND,
        }

        if text in keywords:
            self.tokens.append(Token(keywords[text], text, start_line, start_column))
            return

        if not self._is_valid_identifier(text):
            raise LexerError(
                f"Invalid identifier '{text}' at line {start_line}, column {start_column}"
            )

        self.tokens.append(Token(TokenType.ID, text, start_line, start_column))

    def _tokenize_number(self):
        start_line = self.line
        start_column = self.column
        number = ""

        while not self._is_at_end() and self._peek().isdigit():
            number += self._advance()

        self.tokens.append(Token(TokenType.VALUE, number, start_line, start_column))

    def _consume_whitespace(self):
        while not self._is_at_end() and self._peek().isspace():
            self._advance()

    def _is_valid_identifier(self, text):
        if len(text) == 0:
            return False

        if not text[0].islower():
            return False

        for char in text:
            if not (char.islower() or char.isdigit() or char == "_"):
                return False

        return True

    def _peek(self):
        return self.source_code[self.position]

    def _advance(self):
        current_char = self.source_code[self.position]
        self.position += 1

        if current_char == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

        return current_char

    def _is_at_end(self):
        return self.position >= len(self.source_code)

    def _add_token(self, token_type, value):
        self.tokens.append(Token(token_type, value, self.line, self.column))