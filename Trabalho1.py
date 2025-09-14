class Paciente:
    def __init__(self, numero, cor):
        self.numero = numero  # Armazena o número do paciente
        self.cor = cor  # Armazena a cor do cartão Amarelo ou Verde (A, V)
        self.proximo = None

class Lista:
    def __init__(self):
        self.head = None
        self.card_V = 1
        self.card_A = 201

    def inserirSemPrioridade(self, paciente):
        if self.head == None:
            self.head = paciente
        else:
            x = self.head
            while x.proximo:
                x = x.proximo
            x.proximo = paciente

    def inserirComPrioridade(self, paciente):
        if self.head == None or self.head.cor == "V":
            paciente.proximo = self.head
            self.head = paciente
        else:
            y = self.head
            while y.proximo and y.proximo.cor == "A":
                y = y.proximo
            paciente.proximo = y.proximo
            y.proximo = paciente

    def inserir(self):
        cor = input("Informe a cor do cartão (A/V): ").strip().upper()
        if cor not in ['A', 'V']:
            print("Cor invalida. Use apenas 'A' ou 'V'!")
            return

        if cor == 'V':
            numero = self.card_V
            self.card_V += 1
        else:  # cor == 'A'
            numero = self.card_A
            self.card_A += 1

        novo_paciente = Paciente(numero, cor)

        if self.head is None:
            self.head = novo_paciente
        elif cor == 'V':
            self.inserirSemPrioridade(novo_paciente)
        else:  # cor == 'A'
            self.inserirComPrioridade(novo_paciente)

        print(f"Paciente adicionado! Cartão:{cor} / Número: {numero}.")

    def imprimirListaEspera(self):
        if self.head == None:
            print("Não há pacientes na fila.")
            return

        z = self.head
        print("Lista -> ", end=" ")
        while z:
            print(f"[{z.cor},{z.numero}]", end=" ")
            z = z.proximo
        print()

    def atenderPaciente(self):
        if self.head is None:
            print("Não há pacientes na fila para atender.")
        else:
            print(f"Em atendimento! Cartão de cor:{self.head.cor}, Número:{self.head.numero}")
            self.head = self.head.proximo

# Programa principal
lista = Lista()
while True:
    print("\n--- MENU ---")
    print("1 – Adicionar paciente à fila")
    print("2 – Mostrar pacientes na fila")
    print("3 – Chamar paciente")
    print("4 – Sair")

    opcao = input(">> ")

    if opcao == '1':
        lista.inserir()
    elif opcao == '2':
        lista.imprimirListaEspera()
    elif opcao == '3':
        lista.atenderPaciente()
    elif opcao == '4':
        print("Encerrando...")
        break
    else:
        print("Opção invalida. Tente novamente.")