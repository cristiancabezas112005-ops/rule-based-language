from ast_nodes import (
    Program,
    AndCondition,
    ComparisonCondition,
    FactCondition,
)


class Interpreter:
    def __init__(self, program: Program, variables=None, initial_facts=None):
        self.program = program
        self.variables = variables if variables is not None else {}
        self.active_facts = set(initial_facts) if initial_facts is not None else set()
        self.generated_facts = set()
        self.fired_rules = set()

    def execute(self):
        """
        Executes the program until a fixed point is reached.
        A fixed point is reached when no new facts are generated.
        """
        while True:
            actions_to_apply = set()

            for rule in self.program.rules:
                if self._evaluate_condition(rule.condition):
                    actions_to_apply.add(rule.action.fact_name)
                    self.fired_rules.add(rule.name)

            new_facts = actions_to_apply - self.active_facts

            if not new_facts:
                break

            self.active_facts.update(new_facts)
            self.generated_facts.update(new_facts)

        return sorted(self.generated_facts)

    def _evaluate_condition(self, condition):
        if isinstance(condition, AndCondition):
            return (
                self._evaluate_condition(condition.left)
                and self._evaluate_condition(condition.right)
            )

        if isinstance(condition, ComparisonCondition):
            return self._evaluate_comparison(condition)

        if isinstance(condition, FactCondition):
            return condition.identifier in self.active_facts

        return False

    def _evaluate_comparison(self, condition):
        identifier = condition.identifier
        operator = condition.operator
        expected_value = condition.value

        if identifier not in self.variables:
            return False

        actual_value = self.variables[identifier]

        if operator == ">":
            return actual_value > expected_value

        if operator == "<":
            return actual_value < expected_value

        if operator == "=":
            return actual_value == expected_value

        return False