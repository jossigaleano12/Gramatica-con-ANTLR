from antlr4 import *
from IfGrammarLexer import IfGrammarLexer
from IfGrammarParser import IfGrammarParser

def analizar_codigo(codigo):
    input_stream = InputStream(codigo)
    lexer = IfGrammarLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = IfGrammarParser(stream)

    parser.program()
    print("Código válido")

# Código de prueba
codigo = """
// comentario
if (x > 10) {
    y = 5;
} else {
    y = 20;
}
"""

analizar_codigo(codigo)
