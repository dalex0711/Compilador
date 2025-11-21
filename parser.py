
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current_token = self.tokens[0] if tokens else None

    def advance(self):
        """Avanza al siguiente token"""
        self.pos += 1
        if self.pos < len(self.tokens):
            self.current_token = self.tokens[self.pos]
        else:
            self.current_token = None

    def expect(self, token_type):
        """Verifica que el token actual sea del tipo esperado"""
        if self.current_token is None:
            raise SyntaxError(f"Se esperaba {token_type} pero se llegó al final")
        if self.current_token.type != token_type:
            raise SyntaxError(
                f"Línea {self.current_token.line}: Se esperaba {token_type}, "
                f"pero se encontró {self.current_token.type}({self.current_token.value})"
            )
        value = self.current_token.value
        self.advance()
        return value

    def expect_any(self, *token_types):
        """Verifica que el token actual sea uno de los tipos esperados"""
        if self.current_token is None:
            raise SyntaxError(f"Se esperaba uno de {token_types} pero se llegó al final")
        if self.current_token.type not in token_types:
            raise SyntaxError(
                f"Línea {self.current_token.line}: Se esperaba uno de {token_types}, "
                f"pero se encontró {self.current_token.type}({self.current_token.value})"
            )
        value = self.current_token.value
        self.advance()
        return value

    def parse(self):
        """Punto de entrada del parser"""
        statements = []
        while self.current_token is not None:
            stmt = self.statement()
            if stmt:
                statements.append(stmt)
        return statements

    def statement(self):
        """Reconoce una declaración o sentencia"""
        if self.current_token is None:
            return None

        # Declaración: nombre Tipo;
        if self.current_token.type == "IDENT":
            next_pos = self.pos + 1
            if next_pos < len(self.tokens) and self.tokens[next_pos].type == "TYPE":
                return self.declaration()
            else:
                return self.assignment()

        # Mensaje: Mensaje.Texto("...");
        elif self.current_token.type == "MENSAJE":
            return self.message_statement()

        else:
            raise SyntaxError(
                f"Línea {self.current_token.line}: Sentencia no reconocida "
                f"que inicia con {self.current_token.type}"
            )

    def declaration(self):
        """nombre Tipo;"""
        var_name = self.expect("IDENT")
        var_type = self.expect("TYPE")
        self.expect("SEMICOLON")
        return ("DECLARATION", var_name, var_type)

    def assignment(self):
        """variable = expresión;"""
        var_name = self.expect("IDENT")
        self.expect("EQUALS")
        expr = self.expression()
        self.expect("SEMICOLON")
        return ("ASSIGNMENT", var_name, expr)

    def message_statement(self):
        """Mensaje.Texto("...");"""
        self.expect("MENSAJE")
        self.expect("DOT")
        method = self.expect_any("IDENT", "TYPE")  # Acepta IDENT o TYPE
        self.expect("LPAREN")
        message = self.expect("STRING_LITERAL")
        self.expect("RPAREN")
        self.expect("SEMICOLON")
        return ("MESSAGE", message)

    def expression(self):
        """Expresión aritmética o valor"""
        # Captura.Tipo()
        if self.current_token and self.current_token.type == "CAPTURA":
            return self.capture_expression()
        
        return self.additive_expression()

    def capture_expression(self):
        """Captura.Tipo()"""
        self.expect("CAPTURA")
        self.expect("DOT")
        tipo = self.expect_any("IDENT", "TYPE")  # Acepta IDENT o TYPE
        self.expect("LPAREN")
        self.expect("RPAREN")
        return ("CAPTURE", tipo)

    def additive_expression(self):
        """Maneja + y -"""
        left = self.multiplicative_expression()

        while self.current_token and self.current_token.type in ("PLUS", "MINUS"):
            op = self.current_token.type
            self.advance()
            right = self.multiplicative_expression()
            left = ("BINOP", op, left, right)

        return left

    def multiplicative_expression(self):
        """Maneja * y /"""
        left = self.primary_expression()

        while self.current_token and self.current_token.type in ("MULT", "DIV"):
            op = self.current_token.type
            self.advance()
            right = self.primary_expression()
            left = ("BINOP", op, left, right)

        return left

    def primary_expression(self):
        """Valores básicos: números, strings, variables, paréntesis"""
        if self.current_token is None:
            raise SyntaxError("Expresión incompleta")

        # Paréntesis
        if self.current_token.type == "LPAREN":
            self.advance()
            expr = self.additive_expression()
            self.expect("RPAREN")
            return expr

        # Literales
        if self.current_token.type == "ENTERO_LITERAL":
            value = self.current_token.value
            self.advance()
            return ("INT", value)

        if self.current_token.type == "REAL_LITERAL":
            value = self.current_token.value
            self.advance()
            return ("REAL", value)

        if self.current_token.type == "STRING_LITERAL":
            value = self.current_token.value
            self.advance()
            return ("STRING", value)

        # Variables
        if self.current_token.type == "IDENT":
            value = self.current_token.value
            self.advance()
            return ("VAR", value)

        raise SyntaxError(
            f"Línea {self.current_token.line}: Token inesperado "
            f"{self.current_token.type}({self.current_token.value})"
        )