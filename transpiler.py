import ast

OPCODES = {
    "SET_A": "001",
    "SET_B": "002",
    "MOVE_AB": "010",
    "MOVE_BA": "011",
    "LOAD": "012",
    "STORE": "020",
    "PUSH": "021",
    "POP": "022",
    "ADD": "100",
    "SUB": "101",
    "MUL": "102",
    "OUT_C": "211",
    "OUT_N": "212",
    "HALT": "222",
}


def to_ternary(n, length=5):
    digits = []
    temp = n
    for _ in range(length):
        digits.append(str(temp % 3))
        temp //= 3
    return "".join(reversed(digits))


class IllTranspiler(ast.NodeVisitor):
    def __init__(self):
        self.instructions = []
        self.vars = {}
        self.next_mem = 0

    def get_var_addr(self, node):
        """Safely gets the memory address for a variable name node."""
        if isinstance(node, ast.Name):
            name = node.id
            if name not in self.vars:
                self.vars[name] = self.next_mem
                self.next_mem += 1
            return self.vars[name]
        raise ValueError(f"Unsupported assignment target: {type(node)}")

    def visit_Assign(self, node):
        # Targets is a list (e.g., x = y = 10), we'll just take the first one
        target_node = node.targets[0]
        addr = self.get_var_addr(target_node)

        # Case 1: x = 10 (Constant)
        if isinstance(node.value, ast.Constant):
            val = node.value.value
            self.instructions.append(OPCODES["SET_A"] + to_ternary(val))
            self.instructions.append(OPCODES["SET_B"] + to_ternary(addr))
            self.instructions.append(OPCODES["STORE"])

        # Case 2: z = x + y (BinOp)
        elif isinstance(node.value, ast.BinOp):
            left_addr = self.get_var_addr(node.value.left)
            right_addr = self.get_var_addr(node.value.right)

            # Load Left into A, push to stack
            self.instructions.append(OPCODES["SET_B"] + to_ternary(left_addr))
            self.instructions.append(OPCODES["LOAD"])
            self.instructions.append(OPCODES["PUSH"])

            # Load Right into A, move to B
            self.instructions.append(OPCODES["SET_B"] + to_ternary(right_addr))
            self.instructions.append(OPCODES["LOAD"])
            self.instructions.append(OPCODES["MOVE_AB"])

            # Pop Left back to A
            self.instructions.append(OPCODES["POP"])

            if isinstance(node.value.op, ast.Add):
                self.instructions.append(OPCODES["ADD"])
            elif isinstance(node.value.op, ast.Sub):
                self.instructions.append(OPCODES["SUB"])
            elif isinstance(node.value.op, ast.Mult):
                self.instructions.append(OPCODES["MUL"])

            # Store result from A into target addr
            self.instructions.append(OPCODES["SET_B"] + to_ternary(addr))
            self.instructions.append(OPCODES["STORE"])

    def visit_Call(self, node):
        # Handle: print(var)
        if isinstance(node.func, ast.Name) and node.func.id == "print":
            arg = node.args[0]
            addr = self.get_var_addr(arg)
            self.instructions.append(OPCODES["SET_B"] + to_ternary(addr))
            self.instructions.append(OPCODES["LOAD"])
            self.instructions.append(OPCODES["OUT_N"])

    def finalize(self):
        self.instructions.append(OPCODES["HALT"])
        raw = "".join(self.instructions)
        mapping = {"0": "l", "1": "I", "2": "|"}
        return "".join(mapping[c] for c in raw)


# --- Test with safe node handling ---
py_code = """
x = 10
y = 5
z = x + y
print(z)
"""

tree = ast.parse(py_code)
transpiler = IllTranspiler()
transpiler.visit(tree)
print(transpiler.finalize())

