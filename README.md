# 🚀 Compilador de Lenguaje Personalizado

Analizador léxico y sintáctico para un lenguaje de programación personalizado con tipos de datos, captura de entrada y mensajes de salida.

## 📋 Características del Lenguaje

### Tipos de Datos
- `Texto`: Cadenas de texto
- `Entero`: Números enteros
- `Real`: Números decimales

### Sintaxis Soportada

#### Declaración de Variables
```
num1 Entero;
nombre Texto;
pi Real;
```

#### Asignaciones
```
num1 = 25;
nombre = "Alejandra";
pi = 3.1416;
pi = 3,1416;  # También soporta coma decimal
suma = num1 + (num2 * num3);
```

#### Captura de Datos
```
nombre = Captura.Texto();
edad = Captura.Entero();
altura = Captura.Real();
```

#### Mensajes de Salida
```
Mensaje.Texto("Esto es una prueba");
```

## 🏗️ Arquitectura del Proyecto

```
compiladores1/
│
├── lexer.py              # Analizador léxico
├── tokens.py             # Definición de tokens
├── parser.py             # Analizador sintáctico
├── semantic_analyzer.py  # Analizador semántico
├── main.py               # Archivo principal de ejecución
├── test_semantic.py      # Pruebas del analizador semántico
├── run_tests.py          # Suite de pruebas automatizadas
├── README.md             # Este archivo
└── .gitignore            # Archivos ignorados por Git
```

## 📦 Requisitos

- Python 3.8 o superior
- No requiere librerías externas (solo usa módulos estándar de Python)

## 🚀 Instalación y Ejecución

### 1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/compiladores1.git
cd compiladores1
```

### 2. Verificar versión de Python
```bash
python --version
```
Debe ser Python 3.8 o superior.

### 3. Ejecutar el compilador

#### Opción A: Usando el código de ejemplo incluido
```bash
python main.py
```

#### Opción B: Crear tu propio archivo de código
1. Crea un archivo con extensión `.txt` o sin extensión con tu código
2. Modifica `main.py` para leer desde archivo:

```python
# En main.py
if __name__ == "__main__":
    with open('mi_codigo.txt', 'r', encoding='utf-8') as f:
        code = f.read()
    
    # ... resto del código
```

3. Ejecuta:
```bash
python main.py
```

#### Opción C: Ejecutar pruebas automatizadas
```bash
python run_tests.py
```
Este comando ejecuta una suite completa de pruebas que valida todas las características del compilador.

## 📝 Ejemplo de Uso

### Código de Entrada
```
num1 Entero;
num1 = 25;
nombre Texto;
n1 Real;
nombre = Captura.Texto();
suma = num1 + (num2 * num3);
Mensaje.Texto("Esto es una prueba");
```

### Salida Esperada
```
=== ANÁLISIS LÉXICO ===
IDENT(num1, linea=2, col=5)
TYPE(Entero, linea=2, col=10)
SEMICOLON(;, linea=2, col=16)
...

=== ANÁLISIS SINTÁCTICO ===
('DECLARATION', 'num1', 'Entero')
('ASSIGNMENT', 'num1', ('INT', '25'))
('DECLARATION', 'nombre', 'Texto')
('DECLARATION', 'n1', 'Real')
('ASSIGNMENT', 'nombre', ('CAPTURE', 'Texto'))
('ASSIGNMENT', 'suma', ('BINOP', 'PLUS', ('VAR', 'num1'), ('BINOP', 'MULT', ('VAR', 'num2'), ('VAR', 'num3'))))
('MESSAGE', '"Esto es una prueba"')

✓ Análisis sintáctico exitoso
```

## 🔧 Estructura de los Módulos

### `tokens.py`
Define los tipos de tokens y patrones regex para reconocerlos.

### `lexer.py`
Convierte el código fuente en una lista de tokens.

### `parser.py`
Analiza la estructura sintáctica y genera un Árbol de Sintaxis Abstracta (AST).

### `main.py`
Punto de entrada que ejecuta el análisis léxico y sintáctico.

## ✅ Estado del Proyecto

- [x] Análisis Léxico
- [x] Análisis Sintáctico
- [x] Reconocimiento de expresiones aritméticas
- [x] Captura de datos
- [x] Mensajes de salida
- [x] **Análisis Semántico**
  - [x] Tabla de símbolos
  - [x] Verificación de declaraciones
  - [x] Verificación de tipos
  - [x] Detección de variables no declaradas
  - [x] Detección de variables duplicadas
  - [x] Validación de compatibilidad de tipos
- [ ] Intérprete/Generador de código

## 🐛 Manejo de Errores

El compilador detecta y reporta:
- **Errores Léxicos**: Caracteres no reconocidos
- **Errores Sintácticos**: Estructura gramatical incorrecta
- **Errores Semánticos**: Problemas de tipos y declaraciones

### Errores Semánticos Detectados

#### 1. Variable no declarada
```
x = 10;  // ❌ Error: Variable 'x' no ha sido declarada
```

#### 2. Variable duplicada
```
num1 Entero;
num1 Entero;  // ❌ Error: Variable 'num1' ya fue declarada
```

#### 3. Tipo incompatible en asignación
```
num1 Entero;
num1 = "texto";  // ❌ Error: No se puede asignar 'Texto' a 'Entero'
```

#### 4. Real NO acepta Entero
```
pi Real;
pi = 25;  // ❌ Error: No se puede asignar 'Entero' a 'Real'
```

#### 5. Operaciones aritméticas con Texto
```
nombre Texto;
x = nombre + 5;  // ❌ Error: No se pueden realizar operaciones aritméticas con 'Texto'
```

### Reglas de Compatibilidad de Tipos

| Tipo Variable | Puede Recibir |
|---------------|---------------|
| `Entero` | Literales enteros, variables Entero, `Captura.Entero()` |
| `Real` | Literales reales, variables Real, `Captura.Real()` |
| `Texto` | Literales string, variables Texto, `Captura.Texto()` |

**Nota importante**: `Real` **NO** acepta valores `Entero`. Deben ser del mismo tipo.

### Operaciones Aritméticas

| Operación | Tipos | Resultado |
|-----------|-------|-----------|
| Entero + Entero | ✅ | Entero |
| Real + Real | ✅ | Real |
| Entero + Real | ✅ | Real |
| Real + Entero | ✅ | Real |
| Texto + cualquiera | ❌ | Error |

Ejemplo de error:
```
✗ Error semántico: Línea 5: Tipo incompatible. 
  No se puede asignar 'Texto' a variable 'num1' de tipo 'Entero'
```

## 🤝 Contribuciones

Este es un proyecto académico. Las sugerencias y mejoras son bienvenidas.

## 📄 Licencia

Proyecto académico - Universidad/Institución - 2025

## 👥 Autores

-  Grupo - Desarrollo inicial

## 📚 Referencias

- Compiladores: Principios, técnicas y herramientas (Dragon Book)
- Documentación de Python: https://docs.python.org/3/