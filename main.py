from scanner import Scanner
from parser import Parser
from type_checker import TypeChecker
from interpreter import Interpreter

def main():
    with open("sample.ax") as raw_source:
        source = raw_source.read()
        tokens = Scanner().scans(source)
        ast = Parser().parse_program(tokens)

        TypeChecker().check(ast)
        Interpreter().run(ast)

main()
