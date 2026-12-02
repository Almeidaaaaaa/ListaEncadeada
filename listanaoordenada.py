"""
Lista não ordenada

As operações comumente utilizadas em listas não ordenadas são:
- Vazia: verifica se a lista está vazia.
- Inserir: insere um novo item na estrutura.
- Buscar: verifica se um determinado item está na estrutura.
- Remover: remove um determinado item da estrutura.
- Tamanho: retorna a quantidade de itens da estrutura.
- Imprimir: imprime os itens da estrutura.
"""
class No:
    def __init__(self, inidado):
        self.dado = inidado
        self.proximo = None
        
    def pegaDado(self):
        return self.dado
    
    def pegaProximo(self):
        return self.proximo
    
    def botaDado(self, novoDado):
        self.dado = novoDado
        
    def botaProximo(self, novoProximo):
        self.proximo = novoProximo
        
class ListaNaoOrdenada:
    def __init__(self):
        self.inicio = None
    
    # Operação para Inserir Valor    
    def Inserir(self, item):
        temp = No(item)
        temp.botaProximo(self.inicio)
        self.inicio = temp
            
    # Operação para Buscar Valor    
    def Buscar(self, item):
        atual = self.inicio
        encontrou = False
        while atual != None and not encontrou:
            if atual.pegaDado() == item:
                encontrou = True
            else:
                atual = atual.pegaProximo()
        return encontrou
    
    # Operação para defirnir o Tamanho
    def Tamanho(self):
        atual = self.inicio
        conta = 0
        while atual != None:
            conta = conta + 1
            atual = atual.pegaProximo()
        return conta
    
    # Operação para Imprimir a lista
    def Imprimir(self):
        atual = self.inicio
        while atual != None:
            print(atual.pegaDado())
            atual = atual.pegaProximo()
        return
        


