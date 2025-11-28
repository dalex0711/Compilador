import tkinter as tk
from tkinter import scrolledtext, messagebox
import sys
import io
from lexer import lexer
from parser import Parser
from semantic_analyzer import SemanticAnalyzer, SemanticError
from interpreter import Interpreter

class CostenolIDE:
    def __init__(self, root):
        self.root = root
        self.root.title("Compilador Costeñol - ¡Eche, programa cuadro!")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")

        # Frame principal
        main_frame = tk.Frame(root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Etiqueta de título
        title_label = tk.Label(main_frame, text="Editor de Código Costeñol", font=("Arial", 14, "bold"), bg="#f0f0f0")
        title_label.pack(pady=5)

        # Frame para el editor y números de línea
        editor_frame = tk.Frame(main_frame)
        editor_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        # Números de línea
        self.line_numbers = tk.Text(editor_frame, width=4, padx=3, takefocus=0, border=0,
                                  background='lightgrey', state='disabled', font=("Consolas", 11))
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)

        # Área de texto para el código
        self.code_editor = scrolledtext.ScrolledText(editor_frame, width=80, height=20, font=("Consolas", 11))
        self.code_editor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Sincronizar scroll y actualizar números
        self.code_editor.bind('<KeyRelease>', self.update_line_numbers)
        self.code_editor.bind('<MouseWheel>', self.update_line_numbers)
        self.code_editor.vbar.config(command=self.on_scroll)
        
        # Código de ejemplo
        example_code = '''num1 Entero;
num2 Entero;
nombre Texto;
pi Real;

num1 = 20;
num2 = 5;
pi = 3,1416;
nombre = "Compilador Costeñol";

Mensaje.Texto("¡Hola mundo costeño!");
Mensaje.Texto(nombre);
Mensaje.Texto(num1 + num2);

Si (num1 > num2) {
    Mensaje.Texto("Num1 es mayor, ¡qué vaina buena!");
} Sino {
    Mensaje.Texto("Num2 es mayor o igual, ¡ponte las pilas!");
}
'''
        self.code_editor.insert(tk.END, example_code)
        self.update_line_numbers()

        # Botón de compilar
        self.compile_button = tk.Button(main_frame, text="¡Compilar esa vaina!", command=self.compile_code, 
                                      font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", cursor="hand2")
        self.compile_button.pack(pady=10)

        # Área de resultados
        result_label = tk.Label(main_frame, text="Resultado de la Compilación y Ejecución:", font=("Arial", 12, "bold"), bg="#f0f0f0")
        result_label.pack(pady=5, anchor="w")

        self.output_area = scrolledtext.ScrolledText(main_frame, width=80, height=10, font=("Consolas", 10), state='disabled')
        self.output_area.pack(fill=tk.BOTH, expand=True, pady=5)
        self.output_area.tag_config("error", foreground="red")
        self.output_area.tag_config("success", foreground="green")
        self.output_area.tag_config("info", foreground="blue")
        self.output_area.tag_config("output", foreground="purple", font=("Consolas", 10, "bold"))

    def on_scroll(self, *args):
        self.code_editor.yview(*args)
        self.line_numbers.yview(*args)

    def update_line_numbers(self, event=None):
        line_count = self.code_editor.get('1.0', tk.END).count('\n')
        if line_count is None: line_count = 1
        
        line_numbers_string = "\n".join(str(i) for i in range(1, line_count + 1))
        
        self.line_numbers.config(state='normal')
        self.line_numbers.delete('1.0', tk.END)
        self.line_numbers.insert('1.0', line_numbers_string)
        self.line_numbers.config(state='disabled')

    def log(self, message, tag=None):
        self.output_area.configure(state='normal')
        self.output_area.insert(tk.END, message + "\n", tag)
        self.output_area.see(tk.END)
        self.output_area.configure(state='disabled')

    def clear_log(self):
        self.output_area.configure(state='normal')
        self.output_area.delete(1.0, tk.END)
        self.output_area.configure(state='disabled')

    def compile_code(self):
        self.clear_log()
        code = self.code_editor.get(1.0, tk.END)
        
        if not code.strip():
            self.log("¡Eche! Escribe algo primero, no seas flojo.", "error")
            return

        try:
            # 1. Análisis Léxico
            self.log("=== ANÁLISIS LÉXICO ===", "info")
            tokens = lexer(code)
            # Opcional: mostrar tokens si se desea, pero puede saturar
            # for t in tokens:
            #     self.log(str(t))
            self.log("✓ Análisis léxico melo", "success")

            # 2. Análisis Sintáctico
            self.log("\n=== ANÁLISIS SINTÁCTICO ===", "info")
            parser = Parser(tokens)
            ast = parser.parse()
            self.log("✓ Análisis sintáctico bacano", "success")

            # 3. Análisis Semántico
            self.log("\n=== ANÁLISIS SEMÁNTICO ===", "info")
            semantic = SemanticAnalyzer()
            semantic.analyze(ast)
            self.log("✓ Análisis semántico firme", "success")
            
            # 4. Ejecución (Interpreter)
            self.log("\n=== EJECUCIÓN (OUTPUT) ===", "info")
            interpreter = Interpreter()
            output = interpreter.execute(ast)
            self.log(output, "output")

            self.log("\n¡Todo salió perfecto, cuadro!", "success")

        except SyntaxError as e:
            self.log(f"\n✗ Error Sintáctico: {e}", "error")
        except SemanticError as e:
            self.log(f"\n✗ Error Semántico: {e}", "error")
        except Exception as e:
            self.log(f"\n✗ Error Desconocido: {e}", "error")

if __name__ == "__main__":
    root = tk.Tk()
    app = CostenolIDE(root)
    root.mainloop()
