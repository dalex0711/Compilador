"""
Pruebas del Analizador Semántico
Valida detección de errores semánticos
"""

from lexer import lexer
from parser import Parser
from semantic_analyzer import SemanticAnalyzer, SemanticError

def test_semantic(name, code, should_fail=False, expected_error=None):
    """Ejecuta un caso de prueba semántico"""
    print(f"\n{'='*70}")
    print(f"🧪 TEST: {name}")
    print(f"{'='*70}")
    print(f"Código:\n{code}")
    print(f"\n{'-'*70}")
    
    try:
        tokens = lexer(code)
        parser = Parser(tokens)
        ast = parser.parse()
        
        semantic = SemanticAnalyzer()
        semantic.analyze(ast)
        
        if should_fail:
            print("❌ FALLO: Se esperaba un error semántico pero el análisis fue exitoso")
            return False
        else:
            print("✅ ÉXITO: Análisis semántico exitoso")
            print("\n📋 Tabla de Símbolos:")
            semantic.symbol_table.print_table()
            return True
            
    except SemanticError as e:
        if should_fail:
            print(f"✅ ÉXITO: Error semántico detectado correctamente")
            print(f"   Mensaje: {e}")
            if expected_error and expected_error not in str(e):
                print(f"   ⚠️  ADVERTENCIA: Se esperaba mensaje con '{expected_error}'")
            return True
        else:
            print(f"❌ FALLO: Error semántico inesperado: {e}")
            return False
    except Exception as e:
        print(f"❌ FALLO: Error crítico: {e}")
        return False

if __name__ == "__main__":
    print("🚀 PRUEBAS DEL ANALIZADOR SEMÁNTICO")
    print("="*70)
    
    tests_passed = 0
    tests_total = 0
    
    # ========== CASOS VÁLIDOS ==========
    
    # Test 1: Declaraciones y asignaciones básicas
    tests_total += 1
    if test_semantic("Declaraciones y asignaciones básicas", '''
num1 Entero;
num2 Entero;
num1 = 10;
num2 = 20;
    '''):
        tests_passed += 1
    
    # Test 2: Captura de datos
    tests_total += 1
    if test_semantic("Captura de datos", '''
nombre Texto;
edad Entero;
altura Real;
nombre = Captura.Texto();
edad = Captura.Entero();
altura = Captura.Real();
    '''):
        tests_passed += 1
    
    # Test 3: Operaciones aritméticas Entero + Entero
    tests_total += 1
    if test_semantic("Operaciones Entero + Entero", '''
x Entero;
y Entero;
z Entero;
x = 10;
y = 20;
z = x + y;
    '''):
        tests_passed += 1
    
    # Test 4: Operaciones aritméticas Real + Real
    tests_total += 1
    if test_semantic("Operaciones Real + Real", '''
x Real;
y Real;
z Real;
x = 3,14;
y = 2,71;
z = x + y;
    '''):
        tests_passed += 1
    
    # Test 5: Operaciones mixtas Entero + Real = Real
    tests_total += 1
    if test_semantic("Operaciones mixtas Entero + Real", '''
x Entero;
y Real;
z Real;
x = 10;
y = 3,14;
z = x + y;
    '''):
        tests_passed += 1
    
    # Test 6: Mensajes
    tests_total += 1
    if test_semantic("Mensajes de salida", '''
Mensaje.Texto("Hola mundo");
Mensaje.Texto("Esto es una prueba");
    '''):
        tests_passed += 1
    
    # ========== CASOS CON ERRORES ==========
    
    # Test 7: Variable no declarada
    tests_total += 1
    if test_semantic("Error: Variable no declarada", '''
x = 10;
    ''', should_fail=True, expected_error="no ha sido declarada"):
        tests_passed += 1
    
    # Test 8: Variable duplicada
    tests_total += 1
    if test_semantic("Error: Variable duplicada", '''
num1 Entero;
num1 Entero;
    ''', should_fail=True, expected_error="ya fue declarada"):
        tests_passed += 1
    
    # Test 9: Tipo incompatible - Entero recibe Texto
    tests_total += 1
    if test_semantic("Error: Entero recibe Texto", '''
num1 Entero;
num1 = "texto";
    ''', should_fail=True, expected_error="Tipo incompatible"):
        tests_passed += 1
    
    # Test 10: Tipo incompatible - Real NO recibe Entero
    tests_total += 1
    if test_semantic("Error: Real NO recibe Entero", '''
pi Real;
pi = 25;
    ''', should_fail=True, expected_error="Tipo incompatible"):
        tests_passed += 1
    
    # Test 11: Operación aritmética con Texto
    tests_total += 1
    if test_semantic("Error: Operación aritmética con Texto", '''
nombre Texto;
x Entero;
resultado Entero;
nombre = "Juan";
x = 5;
resultado = nombre + x;
    ''', should_fail=True, expected_error="Texto"):
        tests_passed += 1
    
    # Test 12: Variable usada antes de declararse
    tests_total += 1
    if test_semantic("Error: Variable en expresión no declarada", '''
x Entero;
y Entero;
x = 10;
y = x + z;
    ''', should_fail=True, expected_error="no ha sido declarada"):
        tests_passed += 1
    
    # Test 13: Asignación de resultado incompatible (Entero recibe Real)
    tests_total += 1
    if test_semantic("Error: Entero recibe resultado Real", '''
x Entero;
y Real;
resultado Entero;
x = 10;
y = 3,14;
resultado = x + y;
    ''', should_fail=True, expected_error="Tipo incompatible"):
        tests_passed += 1
    
    # Resumen final
    print(f"\n{'='*70}")
    print(f"📊 RESUMEN DE PRUEBAS SEMÁNTICAS")
    print(f"{'='*70}")
    print(f"Total de pruebas: {tests_total}")
    print(f"Pruebas exitosas: {tests_passed}")
    print(f"Pruebas fallidas: {tests_total - tests_passed}")
    print(f"Porcentaje de éxito: {(tests_passed/tests_total)*100:.1f}%")
    
    if tests_passed == tests_total:
        print(f"\n🎉 ¡TODAS LAS PRUEBAS SEMÁNTICAS PASARON!")
    else:
        print(f"\n⚠️  Algunas pruebas fallaron. Revisa los resultados arriba.")
