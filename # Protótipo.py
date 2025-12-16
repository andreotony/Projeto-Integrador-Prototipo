# Protótipo
# -------------------------------

class Associado:
    def __init__(self, id, nome, cpf, endereco, telefone, data_entrada, valor_mensalidade, situacao="ativo"):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.endereco = endereco
        self.telefone = telefone
        self.data_entrada = data_entrada
        self.valor_mensalidade = valor_mensalidade
        self.situacao = situacao
        self.historico_pagamentos = []

class Lancamento:
    def __init__(self, id, tipo, categoria, valor, descricao):
        self.id = id
        self.tipo = tipo
        self.categoria = categoria
        self.valor = valor
        self.descricao = descricao

associados = []
lancamentos = []
categorias = ["Mensalidade", "Doação", "Despesa", "Evento"]

# -------------------------------
# Funções principais
# -------------------------------

def cadastrar_associado(nome, cpf, endereco, telefone, data_entrada, valor_mensalidade):
    novo_id = len(associados) + 1
    associado = Associado(novo_id, nome, cpf, endereco, telefone, data_entrada, valor_mensalidade)
    associados.append(associado)
    return associado

def listar_associados():
    return associados

def registrar_pagamento(id_associado, mes, valor):
    for associado in associados:
        if associado.id == id_associado:
            associado.historico_pagamentos.append((mes, valor))

            # 🔥 Adiciona um lançamento financeiro automaticamente
            novo_id = len(lancamentos) + 1
            lancamentos.append(
                Lancamento(
                    novo_id,
                    "entrada",
                    "Mensalidade",
                    valor,
                    f"Mensalidade paga pelo associado {associado.nome}"
                )
            )
            return True
    return False

def listar_inadimplentes(mes_atual):
    inadimplentes = []
    for associado in associados:
        pagou = False
        for mes, valor in associado.historico_pagamentos:
            if mes == mes_atual:
                pagou = True
        if not pagou:
            inadimplentes.append(associado)
    return inadimplentes

def registrar_lancamento(tipo, categoria, valor, descricao):
    novo_id = len(lancamentos) + 1
    lanc = Lancamento(novo_id, tipo, categoria, valor, descricao)
    lancamentos.append(lanc)
    return lanc

def calcular_saldo():
    saldo = 0
    for lanc in lancamentos:
        if lanc.tipo == "entrada":
            saldo += lanc.valor
        else:
            saldo -= lanc.valor
    return saldo

def relatorio_resumo():
    entradas = sum(l.valor for l in lancamentos if l.tipo == "entrada")
    saidas = sum(l.valor for l in lancamentos if l.tipo == "saída")
    saldo = entradas - saidas
    return {
        "Entradas": entradas,
        "Saídas": saidas,
        "Saldo": saldo
    }

# -------------------------------
# MENU INTERATIVO VIA INPUT
# -------------------------------

if __name__ == "__main__":
    while True:
        print("===== MENU ACIB =====")
        print("1 - Cadastrar associado")
        print("2 - Registrar pagamento")
        print("3 - Listar inadimplentes")
        print("4 - Registrar lançamento financeiro")
        print("5 - Ver saldo")
        print("6 - Ver relatório resumo")
        print("7 - Listar associados cadastrados")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("--- Cadastro de Associado ---")
            nome = input("Nome: ")
            cpf = input("CPF: ")
            endereco = input("Endereço: ")
            telefone = input("Telefone: ")
            data = input("Data de entrada (dd/mm/aaaa): ")
            valor = float(input("Valor da mensalidade: "))
            assoc = cadastrar_associado(nome, cpf, endereco, telefone, data, valor)
            print(f"Associado cadastrado com ID {assoc.id}")

        elif opcao == "2":
            print("--- Registrar Pagamento ---")
            id_a = int(input("ID do associado: "))
            mes = input("Mês de referência: ")
            valor = float(input("Valor pago: "))
            if registrar_pagamento(id_a, mes, valor):
                print("Pagamento registrado!")
            else:
                print("Associado não encontrado!")

        elif opcao == "3":
            mes = input("Ver inadimplentes de qual mês? ")
            inad = listar_inadimplentes(mes)
            print("--- Inadimplentes ---")
            if not inad:
                print("Nenhum inadimplente no mês informado.")
            else:
                for a in inad:
                    print(f"{a.id} - {a.nome}")

        elif opcao == "4":
            print("--- Registrar Lançamento ---")
            tipo = input("Tipo (entrada/saída): ")
            categoria = input("Categoria: ")
            valor = float(input("Valor: "))
            desc = input("Descrição: ")
            lanc = registrar_lancamento(tipo, categoria, valor, desc)
            print(f"Lançamento registrado com ID {lanc.id}")

        elif opcao == "5":
            print(f"Saldo atual: R$ {calcular_saldo()}")

        elif opcao == "6":
            print("--- Resumo Financeiro ---")
            resumo = relatorio_resumo()
            for chave, valor in resumo.items():
                print(f"{chave}: R$ {valor}")

        elif opcao == "7":
            print("--- Associados Cadastrados ---")
            for a in associados:
                print(f"{a.id} - {a.nome} | Mensalidade: R$ {a.valor_mensalidade}")

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")
