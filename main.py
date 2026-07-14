contatos = []

while True:
    print("\n==== AGENDA DE CONTATOS ====")
    print("1 - Cadastrar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Editar contato")
    print("5 - Remover contato")
    print("6 - Estatísticas")
    print("7 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "":

        print("❌ Digite uma opção!")
        continue

    # CADASTRAR
    if opcao == "1":

        nome = input("Nome: ").strip()

        if nome == "":
            print("❌ O nome não pode ficar vazio!")
            continue

        if any(c["nome"].lower() == nome.lower() for c in contatos):
            print("❌ Contato já cadastrado!")
            continue

        telefone = input("Telefone: ").strip()

        if telefone == "":
            print("❌ O telefone não pode ficar vazio!")
            continue

        email = input("Email: ").strip()

        if email == "":
            print("❌ O email não pode ficar vazio!")
            continue

        if "@" not in email or "." not in email:
            print("❌ Email inválido!")
            continue

        contato = {
            "nome": nome,
            "telefone": telefone,
            "email": email
        }

        contatos.append(contato)

        print("✅ Contato cadastrado com sucesso!")

    # LISTAR
    elif opcao == "2":

        print("\n==== CONTATOS ====")

        if len(contatos) == 0:
            print("Nenhum contato cadastrado.")

        else:

            for contato in contatos:

                print(f"Nome: {contato['nome']}")
                print(f"Telefone: {contato['telefone']}")
                print(f"Email: {contato['email']}")
                print("-" * 35)

    # BUSCAR
    elif opcao == "3":

        nome = input("Digite o nome: ").strip()

        encontrado = False

        for contato in contatos:

            if contato["nome"].lower() == nome.lower():

                print(f"\nNome: {contato['nome']}")
                print(f"Telefone: {contato['telefone']}")
                print(f"Email: {contato['email']}")

                encontrado = True
                break

        if not encontrado:
            print("❌ Contato não encontrado!")

    # EDITAR
    elif opcao == "4":

        nome = input("Contato para editar: ").strip()

        encontrado = False

        for contato in contatos:

            if contato["nome"].lower() == nome.lower():

                novo_telefone = input("Novo telefone: ").strip()

                if novo_telefone == "":
                    print("❌ Telefone inválido!")
                    encontrado = True
                    break

                novo_email = input("Novo email: ").strip()

                if "@" not in novo_email or "." not in novo_email:
                    print("❌ Email inválido!")
                    encontrado = True
                    break

                contato["telefone"] = novo_telefone
                contato["email"] = novo_email

                print("✅ Contato atualizado!")

                encontrado = True
                break

        if not encontrado:
            print("❌ Contato não encontrado!")

    # REMOVER
    elif opcao == "5":

        nome = input("Contato para remover: ").strip()

        removido = False

        for contato in contatos:

            if contato["nome"].lower() == nome.lower():

                contatos.remove(contato)

                print("✅ Contato removido!")

                removido = True
                break

        if not removido:
            print("❌ Contato não encontrado!")

    # ESTATÍSTICAS
    elif opcao == "6":

        print("\n==== ESTATÍSTICAS ====")

        print(f"Total de contatos: {len(contatos)}")

        if len(contatos) > 0:

            print(f"Primeiro contato: {contatos[0]['nome']}")
            print(f"Último contato: {contatos[-1]['nome']}")

    # SAIR
    elif opcao == "7":

        print("Encerrando sistema...")
        break

    else:

        print("❌ Opção inválida!")