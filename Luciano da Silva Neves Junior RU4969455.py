import json

doacoes = []
INSTITUICOES = ["Casa de Apoio Esperança", "Lar Solidário", "Cozinha Comunitária da Paz"]


def carregar_dados():
    global doacoes
    try:
        with open("doacoes.json", "r", encoding="utf-8") as f:
            doacoes = json.load(f)
    except FileNotFoundError:
        doacoes = []


def salvar_dados():
    with open("doacoes.json", "w", encoding="utf-8") as f:
        json.dump(doacoes, f, indent=4, ensure_ascii=False)


def input_obrigatorio(mensagem):
    while True:
        dado = input(mensagem).strip()
        if dado:
            return dado
        print("Atenção! Este campo não pode ficar vazio.")


def cadastrar_doacao():
    print("\n--- Novo Cadastro de Doação ---")
    nome_responsavel = input_obrigatorio("Nome do responsável pela doação: ")
    aluno = input_obrigatorio("Nome do aluno: ")
    alimento = input_obrigatorio("Tipo de alimento perecível doado: ")
    quantidade = input_obrigatorio("Quantidade em Kg (ex: 2): ")
    doacao = {
        "responsavel": nome_responsavel,
        "aluno": aluno,
        "alimento": alimento,
        "quantidade": quantidade,
        "instituicao": None
    }
    doacoes.append(doacao)
    salvar_dados()
    print("Doação registrada e salva com sucesso!\n")


def listar_doacoes(apenas_pendentes=False):
    if not doacoes:
        print("Nenhuma doação registrada.\n")
        return False

    lista_para_exibir = doacoes if not apenas_pendentes else [d for d in doacoes if d["instituicao"] is None]

    if not lista_para_exibir:
        print("Nenhuma doação pendente de envio.\n")
        return False

    print("\nLista de Doações:")
    for i, d in enumerate(doacoes):
        if d['instituicao']:
            status = f"🟢 Entregue para: {d['instituicao']}"
        else:
            status = "🟡 Aguardando destinação"

        print(f"{i + 1}. {d['alimento']} ({d['quantidade']}kg)")
        print(f"   Responsável: {d['responsavel']} | Aluno: {d['aluno']}")
        print(f"   Status: {status}\n")
    return True


def doar_instituicao():
    tem_doacoes = listar_doacoes(apenas_pendentes=True)
    if not tem_doacoes:
        return

    try:
        indice = int(input("Número da doação a ser encaminhada: ")) - 1
        if indice < 0 or indice >= len(doacoes) or doacoes[indice]["instituicao"] is not None:
            print("Atenção: Número inválido ou doação já encaminhada.\n")
            return

        print("\nInstituições Disponíveis:")
        for i, inst in enumerate(INSTITUICOES):
            print(f"{i + 1}. {inst}")

        inst_indice = int(input("Escolha a instituição (número): ")) - 1
        if inst_indice < 0 or inst_indice >= len(INSTITUICOES):
            print("Atenção: Instituição inválida.\n")
            return

        doacoes[indice]["instituicao"] = INSTITUICOES[inst_indice]
        salvar_dados()
        print("Doação registrada para a instituição com sucesso!\n")

    except ValueError:
        print("Entrada inválida. Tente novamente.\n")


def menu():
    carregar_dados()
    while True:
        print("-" * 52)
        print("#Feito por Luciano da Silva Neves Junior RU:4969455#")
        print("###Sistema de Doações - E.M. Herculano De Mattos###")
        print("-" * 52)
        print("1. Registrar nova doação")
        print("2. Listar todas as doações")
        print("3. Encaminhar doação para instituição")
        print("4. Salvar e Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_doacao()
        elif opcao == "2":
            listar_doacoes()
        elif opcao == "3":
            doar_instituicao()
        elif opcao == "4":
            print("\nDados salvos. Encerrando sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.\n")


if __name__ == "__main__":
    menu()