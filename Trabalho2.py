class Estado:
    def __init__(self, sigla, nomeEstado):
        self.sigla = sigla
        self.nomeEstado = nomeEstado
        self.proximo = None

class Hash:
    def __init__(self):
        self.tabela = [None for _ in range(10)]

    def funcaoHash(self, sigla):
        if sigla.upper() == 'DF':
            return 7
        else:
            return (ord(sigla[0].upper()) + ord(sigla[1].upper())) % 10

    def inserirEstado(self, sigla, nomeEstado):
        indice = self.funcaoHash(sigla)
        novo = Estado(sigla, nomeEstado)
        novo.proximo = self.tabela[indice]
        self.tabela[indice] = novo

    def imprimirTabela(self):
        print()
        for i in range(10):
            print(f"{i}: ", end="")
            atual = self.tabela[i]
            if not atual:
                print("None")
            else:
                while atual:
                    print(f"[{atual.sigla}]", end=" -> ")
                    atual = atual.proximo
                print("None")

estados = [
    ("AC", "Acre"), ("AL", "Alagoas"), ("AP", "Amapá"), ("AM", "Amazonas"),
    ("BA", "Bahia"), ("CE", "Ceará"), ("DF", "Distrito Federal"), ("ES", "Espírito Santo"),
    ("GO", "Goiás"), ("MA", "Maranhão"), ("MT", "Mato Grosso"), ("MS", "Mato Grosso do Sul"),
    ("MG", "Minas Gerais"), ("PA", "Pará"), ("PB", "Paraíba"), ("PR", "Paraná"),
    ("PE", "Pernambuco"), ("PI", "Piauí"), ("RJ", "Rio de Janeiro"), ("RN", "Rio Grande do Norte"),
    ("RS", "Rio Grande do Sul"), ("RO", "Rondônia"), ("RR", "Roraima"), ("SC", "Santa Catarina"),
    ("SP", "São Paulo"), ("SE", "Sergipe"), ("TO", "Tocantins")
]

estadoFicticio = ("SJ", "Selomar Júnior")

# PROGRAMA PRINCIPAL
tabela = Hash()

tabela.imprimirTabela()

for sigla, nome in estados:
    tabela.inserirEstado(sigla, nome)

tabela.imprimirTabela()

tabela.inserirEstado(estadoFicticio[0], estadoFicticio[1])

tabela.imprimirTabela()