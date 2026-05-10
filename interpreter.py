from ast_nodes import *

class Interpreter:

    def __init__(self):
        self.symbol_table = {}

    # ---------------- EXECUTE ----------------

    def execute(self, statements):

        for stmt in statements:
            self.visit(stmt)

    # ---------------- VISITOR ----------------

    def visit(self, node):

        # NUMBER
        if isinstance(node, NumberNode):
            return node.value

        # VARIABLE
        elif isinstance(node, VariableNode):

            if node.name not in self.symbol_table:
                raise Exception(f"Undefined variable '{node.name}'")

            return self.symbol_table[node.name]

        # BINARY OPERATION
        elif isinstance(node, BinaryOpNode):

            left = self.visit(node.left)
            right = self.visit(node.right)

            if node.op == '+':
                return left + right

            elif node.op == '-':
                return left - right

            elif node.op == '*':
                return left * right

            elif node.op == '/':
                return left / right
            
            elif node.op == '<':
                return left < right

            elif node.op == '>':
                return left > right
            elif node.op == '<=':
                return left <= right

            elif node.op == '>=':
                return left >= right

            elif node.op == '==':
                return left == right

            elif node.op == '!=':
                return left != right

        # LET
        elif isinstance(node, LetNode):

            value = self.visit(node.value)

            self.symbol_table[node.name] = value

        elif isinstance(node, AssignNode):

            if node.name not in self.symbol_table:
                raise Exception(f"Undefined variable '{node.name}'")

            value = self.visit(node.value)

            self.symbol_table[node.name] = value

        elif isinstance(node, IfNode):

            condition = self.visit(node.condition)

            if condition:
                for stmt in node.body:
                    self.visit(stmt)


        elif isinstance(node, WhileNode):

            while self.visit(node.condition):

                for stmt in node.body:
                    self.visit(stmt)

        # PRINT
        elif isinstance(node, PrintNode):

            value = self.visit(node.value)

            print(value)

        else:
            raise Exception(f"Unknown node {node}")