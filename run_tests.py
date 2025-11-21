"""
Script de pruebas automatizadas para el compilador
Ejecuta múltiples casos de prueba y muestra los resultados
"""

from lexer import lexer
from parser import Parser

def test_case(name, code, should_fail=False):
    """Ejecuta un caso de prueba"""
    print(f"\n{'='*60}")
    print(f"🧪 TEST: {name}")
    print(f"{'='*60}")
    print(f"Código:\n{code}")
    print(f"\n{'-'*60}")
    
    try:
        tokens = lexer(code)
        print(f"✓ Análisis léxico exitoso ({len(tokens)} tokens)")
        
        parser = Parser(tokens)
        ast = parser.parse()
        print(f"✓ Análisis sintáctico exitoso ({len(ast)} sentencias)")
        
        if should_fail:
            print("❌ FALLO: Se esperaba un error pero el análisis fue exitoso")
            return False
        else:
            print("✅ ÉXITO: Análisis completado correctamente")
            return True
            
    except SyntaxError as e:
        if should_fail:
            print(f"✅ ÉXITO: Error detectado correctamente: {e}")
            return True
        else:
            print(f"❌ FALLO: Error inesperado: {e}")
            return False
    except Exception as e:
        print(f"❌ FALLO: Error crítico: {e}")
        return False

if __name__ == "__main__":
    print("🚀 INICIANDO SUITE DE PRUEBAS DEL COMPILADOR")
    print("="*60)
    
    tests_passed = 0
    tests_total = 0
    
    # Test 1: Declaraciones básicas
    tests_total += 1
    if test_case("Declaraciones de variables", '''
num1 Entero;
nombre Texto;
pi Real;
    '''):
        tests_passed += 1
    
    # Test 2: Asignaciones simples
    tests_total += 1
    if test_case("Asignaciones simples", '''
num1 = 25;
nombre = "Alejandra";
pi = 3,1416;
    '''):
        tests_passed += 1
    
    # Test 3: Captura de datos
    tests_total += 1
    if test_case("Captura de datos", '''
nombre = Captura.Texto();
edad = Captura.Entero();
altura = Captura.Real();
    '''):
        tests_passed += 1
    
    # Test 4: Expresiones aritméticas
    tests_total += 1
    if test_case("Expresiones aritméticas", '''
suma = num1 + num2;
resultado = num1 + (num2 * num3);
complejo = (a + b) * (c - d);
    '''):
        tests_passed += 1
    
    # Test 5: Mensajes
    tests_total += 1
    if test_case("Mensajes de salida", '''
Mensaje.Texto("Hola mundo");
Mensaje.Texto("Esto es una prueba");
    '''):
        tests_passed += 1
    
    # Test 6: Programa completo
    tests_total += 1
    if test_case("Programa completo", '''
num1 Entero;
num2 Entero;
resultado Real;

num1 = Captura.Entero();
num2 = Captura.Entero();
resultado = num1 + num2;

Mensaje.Texto("El resultado es:");
    '''):
        tests_passed += 1
    
    # Test 7: Números con coma decimal
    tests_total += 1
    if test_case("Números decimales con coma", '''
pi = 3,1416;
e = 2,71828;
resultado = pi + e;
    '''):
        tests_passed += 1
    
    # Test 8: Error - Falta punto y coma (debe fallar)
    tests_total += 1
    if test_case("Error: Falta punto y coma", '''
num1 Entero
    ''', should_fail=True):
        tests_passed += 1
    
    # Test 9: Error - Sintaxis incorrecta (debe fallar)
    tests_total += 1
    if test_case("Error: Sintaxis incorrecta", '''
x = ;
    ''', should_fail=True):
        tests_passed += 1
    
    # Resumen final
    print(f"\n{'='*60}")
    print(f"📊 RESUMEN DE PRUEBAS")
    print(f"{'='*60}")
    print(f"Total de pruebas: {tests_total}")
    print(f"Pruebas exitosas: {tests_passed}")
    print(f"Pruebas fallidas: {tests_total - tests_passed}")
    print(f"Porcentaje de éxito: {(tests_passed/tests_total)*100:.1f}%")
    
    if tests_passed == tests_total:
        print(f"\n🎉 ¡TODAS LAS PRUEBAS PASARON!")
    else:
        print(f"\n⚠️  Algunas pruebas fallaron. Revisa los resultados arriba.")
