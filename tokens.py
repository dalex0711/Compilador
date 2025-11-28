# tokens.py
import re

# ------------------------------------------------------
# DEFINICIÓN DE TOKENS DEL LENGUAJE
# ------------------------------------------------------
TOKEN_SPEC = [
    ("REAL_LITERAL",   r"\d+[.,]\d+"),               # 3.1416 o 3,1416 (debe ir antes que ENTERO)
    ("ENTERO_LITERAL", r"\d+"),                      # 25
    ("STRING_LITERAL", r"\".*?\""),                  # "hola"
    ("SI",             r"\bSi\b"),                   # Si (condicional)
    ("SINO",           r"\bSino\b"),                 # Sino (else)
    ("CAPTURA",        r"Captura"),                  # Captura (antes que IDENT)
    ("MENSAJE",        r"Mensaje"),                  # Mensaje (antes que IDENT)
    ("TYPE",           r"\b(Texto|Entero|Real)\b"),  # Tipos (antes que IDENT, con \b)
    ("IDENT",          r"[A-Za-z_][A-Za-z0-9_]*"),   # nombre, num1, suma
    ("DOT",            r"\."),                       # .
    ("EQ",             r"=="),                       # ==
    ("NEQ",            r"!="),                       # !=
    ("LE",             r"<="),                       # <=
    ("GE",             r">="),                       # >=
    ("EQUALS",         r"="),                        # =
    ("LT",             r"<"),                        # <
    ("GT",             r">"),                        # >
    ("SEMICOLON",      r";"),                        # ;
    ("LPAREN",         r"\("),                       # (
    ("RPAREN",         r"\)"),                       # )
    ("LBRACE",         r"\{"),                       # {
    ("RBRACE",         r"\}"),                       # }
    ("PLUS",           r"\+"),                       # +
    ("MINUS",          r"-"),                        # -
    ("MULT",           r"\*"),                       # *
    ("DIV",            r"/"),                        # /
    ("COMMA",          r","),                        # ,
    ("NEWLINE",        r"\n"),                       # saltos de línea
    ("SKIP",           r"[ \t]+"),                   # espacios
    ("MISMATCH",       r"."), 
]

master_pattern = re.compile("|".join(
    f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPEC
))

# ------------------------------------------------------
# OBJETO TOKEN
# ------------------------------------------------------
class Token:
    def __init__(self, type_, value, line, column):
        self.type = type_
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        return f"{self.type}({self.value}, linea={self.line}, col={self.column})"
