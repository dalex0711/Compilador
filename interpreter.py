
class Interpreter:
    def __init__(self):
        self.variables = {}  # Almacena los valores de las variables
        self.output = []     # Almacena la salida para mostrar en la GUI

    def execute(self, ast):
        """Ejecuta el AST completo"""
        self.output = []
        self.variables = {}
        for stmt in ast:
            self.execute_statement(stmt)
        return "\n".join(self.output)

    def execute_statement(self, stmt):
        stmt_type = stmt[0]

        if stmt_type == "DECLARATION":
            # ('DECLARATION', var_name, var_type)
            _, var_name, var_type = stmt
            # Inicializar con valores por defecto
            if var_type == "Entero":
                self.variables[var_name] = 0
            elif var_type == "Real":
                self.variables[var_name] = 0.0
            elif var_type == "Texto":
                self.variables[var_name] = ""

        elif stmt_type == "ASSIGNMENT":
            # ('ASSIGNMENT', var_name, expr)
            _, var_name, expr = stmt
            value = self.evaluate_expression(expr)
            self.variables[var_name] = value

        elif stmt_type == "MESSAGE":
            # ('MESSAGE', expr)
            _, expr = stmt
            value = self.evaluate_expression(expr)
            # Eliminar comillas si es string literal
            if isinstance(value, str) and value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
            self.output.append(str(value))

        elif stmt_type == "IF":
            # ('IF', condition, then_block, else_block)
            _, condition, then_block, else_block = stmt
            if self.evaluate_expression(condition):
                for s in then_block:
                    self.execute_statement(s)
            elif else_block:
                for s in else_block:
                    self.execute_statement(s)

    def evaluate_expression(self, expr):
        expr_type = expr[0]

        if expr_type == "COMPARE":
            # ('COMPARE', op, left, right)
            _, op, left, right = expr
            val_left = self.evaluate_expression(left)
            val_right = self.evaluate_expression(right)
            
            if op == "EQ": return val_left == val_right
            if op == "NEQ": return val_left != val_right
            if op == "LT": return val_left < val_right
            if op == "GT": return val_left > val_right
            if op == "LE": return val_left <= val_right
            if op == "GE": return val_left >= val_right

        if expr_type == "INT":
            return int(expr[1])
        elif expr_type == "REAL":
            # Reemplazar coma por punto para float de Python
            return float(expr[1].replace(',', '.'))
        elif expr_type == "STRING":
            return expr[1]
        elif expr_type == "VAR":
            var_name = expr[1]
            return self.variables.get(var_name, 0)
        
        elif expr_type == "BINOP":
            # ('BINOP', op, left, right)
            _, op, left, right = expr
            val_left = self.evaluate_expression(left)
            val_right = self.evaluate_expression(right)

            # Manejar strings con comillas para operaciones
            if isinstance(val_left, str) and val_left.startswith('"'):
                val_left = val_left[1:-1]
            if isinstance(val_right, str) and val_right.startswith('"'):
                val_right = val_right[1:-1]

            if op == "PLUS":
                return val_left + val_right
            elif op == "MINUS":
                return val_left - val_right
            elif op == "MULT":
                return val_left * val_right
            elif op == "DIV":
                if val_right == 0:
                    raise ZeroDivisionError("División por cero")
                return val_left / val_right
        
        elif expr_type == "CAPTURE":
            # ('CAPTURE', type)
            # Para simplificar en el intérprete básico, retornamos valores dummy
            # En una implementación real, esto pediría input al usuario
            tipo = expr[1]
            if tipo == "Entero":
                return 0
            elif tipo == "Real":
                return 0.0
            else:
                return '"[Texto Capturado]"'

        return None
