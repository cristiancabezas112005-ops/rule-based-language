# Rule-Based Language with Execution and Static Analysis

## Project Information

This project implements a rule-based language interpreter for the Formal Languages course.

The language allows users to define rules of the form:

```txt
rule <id>:
if <condition> then <action>
```

The system performs:

- Lexical analysis
- Syntactic analysis using a manual LL(1) parser
- Abstract Syntax Tree (AST) construction
- Rule interpretation using fixed-point execution
- Basic static analysis

---

## Group Members

- Cristian David Cabezas Jiménez
- Sebastian Agudelo

---

## Tools and Versions

The project was developed and tested using:

- Operating System: Windows 10/11
- Programming Language: Python 3.14.4
- Code Editor: Visual Studio Code
- External parsing libraries: None
- Parser generators: None

This implementation only uses the Python standard library.

---

## Project Structure

```txt
RULE_BASED_LANGUAGE/
│
├── examples/
│   ├── case1.rules
│   ├── case1.state
│   ├── case2.rules
│   ├── case2.state
│   ├── case3.rules
│   ├── case3.state
│   ├── case4.rules
│   ├── case4.state
│   ├── case5.rules
│   ├── case5.state
│   ├── case6.rules
│   ├── case6.state
│   ├── case7.rules
│   ├── case7.state
│   ├── case8.rules
│   ├── case8.state
│   ├── case9.rules
│   └── case9.state
│
├── tests/
│   └── manual_tests.md
│
├── ast_nodes.py
├── errors.py
├── interpreter.py
├── lexer.py
├── main.py
├── parser_ll1.py
├── README.md
├── static_analysis.py
└── tokens.py
```

---

## Language Description

The implemented language supports rules with the following format:

```txt
rule <id>:
if <condition> then <action>
```

### Supported Conditions

The language supports:

1. Comparisons:

```txt
id > value
id < value
id = value
```

2. Active facts:

```txt
alert
fan_on
a
```

3. Conjunctions using `AND`:

```txt
temp > 30 AND humidity < 50
```

### Supported Actions

An action activates a fact:

```txt
then alert
then fan_on
```

---

## Input Format

The program uses two input files:

1. A `.rules` file containing the rules.
2. A `.state` file containing the initial state.

### Example Rules File

```txt
rule r1:
if temp > 30 then alert

rule r2:
if alert then fan_on
```

### Example State File

```txt
temp = 35
```

The initial state may contain:

- Variable assignments:

```txt
temp = 35
humidity = 40
```

- Active facts:

```txt
a
```

Each state element must be written on a separate line.

---

## Identifier and Value Rules

Identifiers must:

- Start with a lowercase letter.
- Contain only lowercase letters, digits, or underscores.

Valid identifiers:

```txt
temp
humidity
fan_on
r1
```

Invalid identifiers:

```txt
Temp
1rule
fan-on
```

Integer values must be non-negative base-10 integers.

---

## Grammar

The original grammar contains left recursion in the condition production:

```txt
Cond → Cond AND Cond | Atom
```

Since this project uses a manual LL(1) parser, the grammar was transformed to remove left recursion.

The implemented LL(1) grammar is:

```txt
Program   → RuleList EOF

RuleList  → Rule RuleList | ε

Rule      → rule id : if Cond then Action

Cond      → Atom CondTail

CondTail  → AND Atom CondTail | ε

Atom      → id AtomTail

AtomTail  → RelOp value | ε

RelOp     → > | < | =

Action    → id
```

This transformation allows the parser to analyze conditions predictively from left to right.

---

## Abstract Syntax Tree

The parser builds an Abstract Syntax Tree using the following node types:

- `Program`
- `Rule`
- `Action`
- `AndCondition`
- `ComparisonCondition`
- `FactCondition`

For example, the rule:

```txt
rule r1:
if temp > 30 AND humidity < 50 then alert
```

is represented conceptually as:

```txt
Program
└── Rule r1
    ├── AndCondition
    │   ├── ComparisonCondition temp > 30
    │   └── ComparisonCondition humidity < 50
    └── Action alert
```

---

## Execution Model

The interpreter evaluates the rules using fixed-point execution.

The execution process is:

1. Load the initial variables and facts.
2. Evaluate all rules.
3. Collect the actions whose conditions are true.
4. Add the generated facts to the active fact set.
5. Repeat the process until no new facts are generated.

This guarantees that rule chains are fully evaluated.

For example:

```txt
rule r1:
if a then b

rule r2:
if b then c

rule r3:
if c then d
```

With initial state:

```txt
a
```

The generated output is:

```txt
b
c
d
```

---

## Output Format

The output contains the generated facts, one per line.

Facts are printed:

- At most once.
- In lexicographic order.
- Without additional labels or text.

If no facts are generated, the output is:

```txt
(no output)
```

---

## Static Analysis

The project includes a basic static analysis module.

Static analysis is enabled with the `--analysis` option.

The analyzer detects:

### 1. Conflicts

A conflict occurs when two or more rules generate the same action.

Example:

```txt
Action fan_on generated by r1, r2
```

### 2. Redundant Rules

A redundancy occurs when two or more rules have the same condition and the same action.

Example:

```txt
Redundant rules: r1, r2
```

### 3. Potentially Inactive Rules

A rule is reported as potentially inactive when it does not fire during execution and its action does not contribute to another rule dependency.

Example:

```txt
Potentially inactive rule: r3
```

---

## How to Run the Project

Open a terminal in the root folder of the project.

The basic command is:

```bash
python main.py <rules_file> <state_file>
```

Example:

```bash
python main.py examples/case1.rules examples/case1.state
```

To run the program with static analysis, use:

```bash
python main.py <rules_file> <state_file> --analysis
```

Example:

```bash
python main.py examples/case6.rules examples/case6.state --analysis
```

---

## Manual Test Cases

### Case 1

Command:

```bash
python main.py examples/case1.rules examples/case1.state
```

Expected output:

```txt
alert
```

---

### Case 2

Command:

```bash
python main.py examples/case2.rules examples/case2.state
```

Expected output:

```txt
alert
fan_on
```

---

### Case 3

Command:

```bash
python main.py examples/case3.rules examples/case3.state
```

Expected output:

```txt
(no output)
```

---

### Case 4

Command:

```bash
python main.py examples/case4.rules examples/case4.state
```

Expected output:

```txt
alert
```

---

### Case 5

Command:

```bash
python main.py examples/case5.rules examples/case5.state
```

Expected output:

```txt
(no output)
```

---

### Case 6: Conflict Analysis

Command:

```bash
python main.py examples/case6.rules examples/case6.state --analysis
```

Expected output:

```txt
fan_on
Action fan_on generated by r1, r2
```

---

### Case 7: Redundancy Analysis

Command:

```bash
python main.py examples/case7.rules examples/case7.state --analysis
```

Expected output:

```txt
alert
Redundant rules: r1, r2
```

---

### Case 8: Potentially Inactive Rule

Command:

```bash
python main.py examples/case8.rules examples/case8.state --analysis
```

Expected output:

```txt
(no output)
Potentially inactive rule: r3
```

---

### Case 9: Fixed Point Chain

Command:

```bash
python main.py examples/case9.rules examples/case9.state
```

Expected output:

```txt
b
c
d
e
```

This case verifies that the interpreter repeatedly evaluates the rules until reaching a fixed point.

---

## Design Decisions

### Manual Lexer

The lexer was implemented manually. It recognizes:

- Keywords: `rule`, `if`, `then`, `AND`
- Identifiers
- Integer values
- Symbols: `:`, `>`, `<`, `=`

### Manual LL(1) Parser

The parser was also implemented manually. No parser generators or external parsing libraries were used.

The parser consumes tokens produced by the lexer and builds an AST.

### Modular Design

The implementation is divided into separate modules:

- `tokens.py`: token definitions
- `lexer.py`: lexical analysis
- `parser_ll1.py`: syntactic analysis
- `ast_nodes.py`: AST node definitions
- `interpreter.py`: rule execution
- `static_analysis.py`: static analysis
- `errors.py`: custom exceptions
- `main.py`: command-line execution

This separation improves readability, maintainability, and presentation clarity.

---

## Limitations

The base implementation intentionally does not include additional language features such as:

- `OR`
- `NOT`
- Parentheses
- Negative integers
- Floating-point values

This follows the required base language specification.

---

## Conclusion

This project implements a complete rule-based language processor.

It follows the classical structure of a simple compiler/interpreter:

```txt
Source Code
→ Lexer
→ Tokens
→ Parser
→ AST
→ Interpreter
→ Output
```

The system also includes static analysis to detect conflicts, redundant rules, and potentially inactive rules.
