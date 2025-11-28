from tokens import TOKEN_SPEC, master_pattern, Token

# ------------------------------------------------------
# LÉXICO
# ------------------------------------------------------
def lexer(code):
    line_num = 1
    line_start = 0
    tokens = []

    for mo in master_pattern.finditer(code):
        kind = mo.lastgroup
        value = mo.group()
        column = mo.start() - line_start + 1

        if kind == "NEWLINE":
            line_num += 1
            line_start = mo.end()
        elif kind == "SKIP":
            continue
        elif kind == "MISMATCH":
            raise SyntaxError(
                f"Error léxico línea {line_num}, col {column}: ¡Eche cuadro! Ese símbolo '{value}' no aguanta, está mal escrito."
            )
        else:
            tokens.append(Token(kind, value, line_num, column))

    return tokens

# ------------------------------------------------------
# PRUEBA DE EJECUCIÓN
# ------------------------------------------------------
if __name__ == "__main__":
    code = '''
    num1 Entero;
    num1 = 25.5;
    nombre Texto;
    n1 Real;
    nombre = Captura.Texto();
    suma = num1 + (num2 * num3);
    Mensaje.Texto("Esto es una prueba");
    '''

    resultado = lexer(code)
    for t in resultado:
        print(t)
