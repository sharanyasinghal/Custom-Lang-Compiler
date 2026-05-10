from parser import parser
from interpreter import Interpreter

import os

# ---------------- READ FILE ----------------

current_dir = os.path.dirname(__file__)
file_path = os.path.join(current_dir, "test.txt")

with open(file_path, "r") as file:
    data = file.read()

# ---------------- PARSE ----------------

ast = parser.parse(data)

print("\n===== AST =====\n")

for stmt in ast:
    print(stmt)

# ---------------- EXECUTE ----------------

print("\n===== OUTPUT =====\n")

interpreter = Interpreter()

interpreter.execute(ast)