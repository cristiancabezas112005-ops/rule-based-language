import sys

from lexer import Lexer
from parser_ll1 import ParserLL1
from interpreter import Interpreter
from static_analysis import StaticAnalyzer


def read_file(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def is_valid_identifier(text):
    if len(text) == 0:
        return False

    if not text[0].islower():
        return False

    for char in text:
        if not (char.islower() or char.isdigit() or char == "_"):
            return False

    return True


def parse_state(state_text):
    variables = {}
    facts = set()

    lines = state_text.splitlines()

    for line_number, line in enumerate(lines, start=1):
        line = line.strip()

        if line == "":
            continue

        if "=" in line:
            parts = line.split("=")

            if len(parts) != 2:
                raise ValueError(f"Invalid state assignment at line {line_number}")

            identifier = parts[0].strip()
            value_text = parts[1].strip()

            if not is_valid_identifier(identifier):
                raise ValueError(f"Invalid identifier '{identifier}' at line {line_number}")

            if not value_text.isdigit():
                raise ValueError(f"Invalid integer value '{value_text}' at line {line_number}")

            variables[identifier] = int(value_text)

        else:
            identifier = line

            if not is_valid_identifier(identifier):
                raise ValueError(f"Invalid fact '{identifier}' at line {line_number}")

            facts.add(identifier)

    return variables, facts


def run_program(rules_path, state_path, show_analysis=False):
    source_code = read_file(rules_path)
    state_text = read_file(state_path)

    lexer = Lexer(source_code)
    tokens = lexer.tokenize()

    parser = ParserLL1(tokens)
    ast = parser.parse()

    variables, initial_facts = parse_state(state_text)

    interpreter = Interpreter(ast, variables, initial_facts)
    output = interpreter.execute()

    if len(output) == 0:
        print("(no output)")
    else:
        for fact in output:
            print(fact)

    if show_analysis:
        analyzer = StaticAnalyzer(ast)
        analysis_messages = analyzer.analyze(
            interpreter.fired_rules,
            variables,
            initial_facts,
        )

        for message in analysis_messages:
            print(message)


def main():
    if len(sys.argv) not in [3, 4]:
        print("Usage: python main.py <rules_file> <state_file> [--analysis]")
        return

    rules_path = sys.argv[1]
    state_path = sys.argv[2]

    show_analysis = False

    if len(sys.argv) == 4:
        if sys.argv[3] == "--analysis":
            show_analysis = True
        else:
            print("Invalid option. Use --analysis")
            return

    run_program(rules_path, state_path, show_analysis)


if __name__ == "__main__":
    main()