"""
Analizador Semántico para el Compilador
Realiza verificación de tipos y tabla de símbolos
"""

# ------------------------------------------------------
# EXCEPCIÓN PERSONALIZADA
# ------------------------------------------------------
class SemanticError(Exception):
    """Excepción para errores semánticos"""
    pass


# ------------------------------------------------------
# TABLA DE SÍMBOLOS
# ------------------------------------------------------
class SymbolTable:
    """Tabla de símbolos para almacenar variables declaradas"""
    
    def __init__(self):
        self.symbols = {}  # {nombre: {'type': tipo, 'line': linea}}
    
    def declare(self, name, var_type, line):
        """Declara una nueva variable"""
        if name in self.symbols:
            raise SemanticError(
                f"Línea {line}: ¡Eche! La variable '{name}' ya la declaraste antes en la línea {self.symbols[name]['line']}. ¡No repitas la vaina!"
            )
        self.symbols[name] = {'type': var_type, 'line': line}
    
    def exists(self, name):
        """Verifica si una variable existe"""
        return name in self.symbols
    
    def get_type(self, name):
        """Obtiene el tipo de una variable"""
        if name not in self.symbols:
            return None
        return self.symbols[name]['type']
    
    def lookup(self, name):
        """Busca información completa de una variable"""
        return self.symbols.get(name)
    
    def print_table(self):
        """Imprime la tabla de símbolos de forma legible"""
        if not self.symbols:
            print("  (Tabla vacía)")
            return
        
        print("┌─────────────────┬─────────┬────────┐")
        print("│ Variable        │ Tipo    │ Línea  │")
        print("├─────────────────┼─────────┼────────┤")
        for name, info in self.symbols.items():
            print(f"│ {name:<15} │ {info['type']:<7} │ {info['line']:<6} │")
        print("└─────────────────┴─────────┴────────┘")


# ------------------------------------------------------
# ANALIZADOR SEMÁNTICO
# ------------------------------------------------------
class SemanticAnalyzer:
    """Analizador semántico que verifica tipos y declaraciones"""
    
    def __init__(self):
        self.symbol_table = SymbolTable()
        self.current_line = 0
    
    def analyze(self, ast):
        """Analiza el AST completo"""
        for stmt in ast:
            self.analyze_statement(stmt)
    
    def analyze_statement(self, stmt):
        """Analiza una sentencia del AST"""
        stmt_type = stmt[0]
        
        if stmt_type == "DECLARATION":
            self.check_declaration(stmt)
        elif stmt_type == "ASSIGNMENT":
            self.check_assignment(stmt)
        elif stmt_type == "MESSAGE":
            self.check_message(stmt)
        elif stmt_type == "IF":
            self.check_if_statement(stmt)
        else:
            raise SemanticError(f"¡Qué vaina es esa! Tipo de sentencia desconocido: {stmt_type}")
    
    def check_if_statement(self, stmt):
        """Valida una sentencia IF"""
        # stmt = ('IF', condition, then_block, else_block)
        _, condition, then_block, else_block = stmt
        
        # Validar condición
        self.infer_type(condition)
        
        # Validar bloques
        for s in then_block:
            self.analyze_statement(s)
            
        if else_block:
            for s in else_block:
                self.analyze_statement(s)
    
    def check_declaration(self, stmt):
        """Valida una declaración de variable"""
        # stmt = ('DECLARATION', var_name, var_type)
        _, var_name, var_type = stmt
        
        # Registrar en la tabla de símbolos
        # Nota: No tenemos número de línea en el AST actual, usamos 0
        self.symbol_table.declare(var_name, var_type, 0)
    
    def check_assignment(self, stmt):
        """Valida una asignación"""
        # stmt = ('ASSIGNMENT', var_name, expression)
        _, var_name, expr = stmt
        
        # Verificar que la variable existe
        if not self.symbol_table.exists(var_name):
            raise SemanticError(
                f"¡Hey! La variable '{var_name}' no existe. ¿De dónde sacaste eso?"
            )
        
        # Obtener el tipo de la variable
        var_type = self.symbol_table.get_type(var_name)
        
        # Inferir el tipo de la expresión
        expr_type = self.infer_type(expr)
        
        # Verificar compatibilidad de tipos
        if not self.is_compatible(var_type, expr_type):
            raise SemanticError(
                f"¡Nombe no! No puedes meter un '{expr_type}' en una variable '{var_name}' que es '{var_type}'. ¡Eso no cuadra!"
            )
    
    def check_message(self, stmt):
        """Valida un mensaje de salida"""
        """Valida un mensaje de salida"""
        # stmt = ('MESSAGE', expression)
        _, expr = stmt
        
        # Inferir el tipo de la expresión para asegurar que es válida
        # Permitimos cualquier tipo (Texto, Entero, Real) ya que se puede imprimir
        self.infer_type(expr)
    
    def infer_type(self, expr):
        """Infiere el tipo de una expresión"""
        if not isinstance(expr, tuple):
            raise SemanticError(f"Esa expresión está rara: {expr}")
        
        expr_type = expr[0]
        
        # Literales
        if expr_type == "INT":
            return "Entero"
        elif expr_type == "REAL":
            return "Real"
        elif expr_type == "STRING":
            return "Texto"
        
        # Variables
        elif expr_type == "VAR":
            var_name = expr[1]
            if not self.symbol_table.exists(var_name):
                raise SemanticError(
                    f"¡Hey! La variable '{var_name}' no existe. ¿De dónde sacaste eso?"
                )
            return self.symbol_table.get_type(var_name)
        
        # Captura
        elif expr_type == "CAPTURE":
            capture_type = expr[1]
            return capture_type  # "Texto", "Entero", o "Real"
        
        # Operaciones binarias
        elif expr_type == "BINOP":
            return self.infer_binop_type(expr)
            
        # Comparaciones
        elif expr_type == "COMPARE":
            # ('COMPARE', op, left, right)
            _, op, left, right = expr
            # Validar tipos de operandos (simplificado)
            self.infer_type(left)
            self.infer_type(right)
            return "Booleano"
        
        else:
            raise SemanticError(f"¡Qué vaina es esa! Tipo de expresión desconocido: {expr_type}")
    
    def infer_binop_type(self, expr):
        """Infiere el tipo de una operación binaria"""
        # expr = ('BINOP', operator, left, right)
        _, operator, left, right = expr
        
        left_type = self.infer_type(left)
        right_type = self.infer_type(right)
        
        # Validar que no se usen operaciones aritméticas con Texto
        if left_type == "Texto" or right_type == "Texto":
            raise SemanticError(
                f"¡Estás loco! No puedes sumar o restar Texto. ¡Eso no se come!"
            )
        
        # Reglas de inferencia de tipos:
        # Entero + Entero = Entero
        # Real + Real = Real
        # Entero + Real = Real
        # Real + Entero = Real
        
        if left_type == "Real" or right_type == "Real":
            return "Real"
        else:
            return "Entero"
    
    def is_compatible(self, var_type, expr_type):
        """Verifica si un tipo de expresión es compatible con el tipo de variable"""
        # Reglas de compatibilidad:
        # 1. Tipos exactos deben coincidir
        # 2. Real NO acepta Entero (según especificación del usuario)
        
        if var_type == expr_type:
            return True
        
        # Real NO acepta Entero
        if var_type == "Real" and expr_type == "Entero":
            return False
        
        return False
