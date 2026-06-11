import sys
print("---TESTANDO MEU PRIMEIRO MÓDULO ---")
print ("Os argumentos que voce passou foram:")
for argumento in sys.argv:
    print(argumento)
    print("\n0 caminho onde o Python procura arquivos é:")
    print(sys.path)