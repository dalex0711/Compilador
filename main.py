from lexer import lexer
from parser import Parser
from semantic_analyzer import SemanticAnalyzer, SemanticError

if __name__ == "__main__":
    code = '''
    num1 Entero;
    num2 Entero;
    num3 Entero;
    nombre Texto;
    edad Entero;
    altura Real;
    suma Entero;
    resultado Real;
    pi Real;
    
    num1 = 25;
    num2 = 10;
    num3 = 5;
    pi = 3,1416;
    nombre = Captura.Texto();
    edad = Captura.Entero();
    altura = Captura.Real();
    suma = num1 + (num2 * num3);
    resultado = pi * 2,0;
    Mensaje.Texto("Esto es una prueba");
    Mensaje.Texto("El valor de pi es 3,1416");
    '''

    print("=== ANÁLISIS LÉXICO ===")
    tokens = lexer(code)
    for t in tokens:
        print(t)

    print("\n=== ANÁLISIS SINTÁCTICO ===")
    parser = Parser(tokens)
    try:
        ast = parser.parse()
        for stmt in ast:
            print(stmt)
        print("\n✓ Análisis sintáctico exitoso")
    except SyntaxError as e:
        print(f"✗ Error sintáctico: {e}")
        exit(1)
    
    print("\n=== ANÁLISIS SEMÁNTICO ===")
    semantic = SemanticAnalyzer()
    try:
        semantic.analyze(ast)
        print("✓ Análisis semántico exitoso")
        print("\n📋 Tabla de Símbolos:")
        semantic.symbol_table.print_table()
    except SemanticError as e:
        print(f"✗ Error semántico: {e}")
        exit(1)