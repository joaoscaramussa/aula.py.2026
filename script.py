# Sistema simples de personagens (terminal)
# Guarda os personagens em uma lista, enquanto o programa está rodando.

personagens = []


def listar_personagens():
    if not personagens:
        print("\nNenhum personagem criado ainda.")
        return

    print("\n--- Personagens ---")
    for i, p in enumerate(personagens):
        print(f"{i + 1}. {p['nome']} | Vida: {p['vida']} | Força: {p['forca']} | Escudo: {p['escudo']}")


def criar_personagem():
    nome = input("Nome do personagem: ")
    vida = int(input("Vida: "))
    forca = int(input("Força: "))
    escudo = int(input("Escudo: "))

    personagem = {
        "nome": nome,
        "vida": vida,
        "forca": forca,
        "escudo": escudo
    }

    personagens.append(personagem)
    print(f"\nPersonagem '{nome}' criado com sucesso!")


def selecionar_personagem():
    listar_personagens()
    if not personagens:
        return

    escolha = int(input("\nDigite o número do personagem que deseja selecionar: "))

    if 1 <= escolha <= len(personagens):
        p = personagens[escolha - 1]
        print(f"\nVocê selecionou: {p['nome']}")
        print(f"Vida: {p['vida']} | Força: {p['forca']} | Escudo: {p['escudo']}")
    else:
        print("\nNúmero inválido.")


def excluir_personagem():
    listar_personagens()
    if not personagens:
        return

    escolha = int(input("\nDigite o número do personagem que deseja excluir: "))

    if 1 <= escolha <= len(personagens):
        removido = personagens.pop(escolha - 1)
        print(f"\nPersonagem '{removido['nome']}' excluído.")
    else:
        print("\nNúmero inválido.")


def menu():
    while True:
        print("\n===== MENU =====")
        print("1 - Criar novo personagem")
        print("2 - Selecionar personagem")
        print("3 - Excluir personagem")
        print("4 - Listar personagens")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            criar_personagem()
        elif opcao == "2":
            selecionar_personagem()
        elif opcao == "3":
            excluir_personagem()
        elif opcao == "4":
            listar_personagens()
        elif opcao == "5":
            print("\nSaindo...")
            break
        else:
            print("\nOpção inválida, tente novamente.")


if __name__ == "__main__":
    menu()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
