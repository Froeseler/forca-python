import random

def escolhe_palavra():
    palavras_programacao = ["codigo", "funcao", "variavel", "loop", "if", "while", "classe", "objeto", "python", "java", "script", "logica", "bug", "byte", "input", "algoritmo", "compilador", "depuracao", "excecao", "biblioteca", "parametro", "estrutura", "booleano", "operador", "sintaxe", "constante", "retorno", "escopo", "instancia", "encapsulamento", "polimorfismo", "recursividade", "multithreading", "criptografia", "interoperabilidade", "framework", "compilacao", "desserializacao", "paralelismo", "serializacao", "concatenar", "inicializacao", "codificacao", "abstracao"]
    return random.choice(palavras_programacao)
