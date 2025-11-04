import csv
import os
import math # Para calcular o total de páginas
from datetime import date # Para pegar a data

# ==== Nomes dos Arquivos ====
ARQUIVO_PRODUTOS = "produtos.csv"
ARQUIVO_DOADORES = "doadores.csv"
ARQUIVO_SOLICITANTES = "solicitantes.csv"
ARQUIVO_DOACOES = "doacoes.csv"
ARQUIVO_RETIRADAS = "retiradas.csv"
ARQUIVO_VOLUNTARIOS = "voluntarios.csv"


# ==== Funções auxiliares ====
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausa():
    input("\nPressione ENTER para continuar...")

# ==== Funções Auxiliares de CSV ====

def ler_estoque():
    produtos = []
    try:
        with open(ARQUIVO_PRODUTOS, "r", newline="", encoding="utf-8") as arquivo:
            reader = csv.reader(arquivo)
            for linha in reader:
                if linha: 
                    produtos.append(linha)
    except FileNotFoundError:
        pass 
    return produtos

def salvar_estoque(lista_produtos):
    with open(ARQUIVO_PRODUTOS, "w", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        writer.writerows(lista_produtos)

def ler_doadores():
    doadores = []
    try:
        with open(ARQUIVO_DOADORES, "r", newline="", encoding="utf-8") as arquivo:
            reader = csv.reader(arquivo)
            for linha in reader:
                if linha: 
                    doadores.append(linha)
    except FileNotFoundError:
        pass 
    return doadores

def ler_solicitantes():
    solicitantes = []
    try:
        with open(ARQUIVO_SOLICITANTES, "r", newline="", encoding="utf-8") as arquivo:
            reader = csv.reader(arquivo)
            for linha in reader:
                if linha: 
                    solicitantes.append(linha)
    except FileNotFoundError:
        pass 
    return solicitantes

def ler_voluntarios():
    voluntarios = []
    try:
        with open(ARQUIVO_VOLUNTARIOS, "r", newline="", encoding="utf-8") as arquivo:
            reader = csv.reader(arquivo)
            for linha in reader:
                if linha: 
                    voluntarios.append(linha)
    except FileNotFoundError:
        with open(ARQUIVO_VOLUNTARIOS, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["username", "password", "security_answer"])
    return voluntarios

def salvar_voluntarios(lista_voluntarios):
    with open(ARQUIVO_VOLUNTARIOS, "w", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        writer.writerows(lista_voluntarios)


# ==== FUNÇÕES DE LOGIN E CADASTRO ====

def verificar_login_voluntario(usuario, senha):
    lista_voluntarios = ler_voluntarios()
    for vol in lista_voluntarios:
        if vol[0].lower() == usuario.lower() and vol[1] == senha:
            return True
    return False

def cadastrar_voluntario():
    limpar_tela()
    print("=== CADASTRO DE VOLUNTÁRIO ===")
    usuario = input("Escolha um nome de usuário: ")

    lista_voluntarios = ler_voluntarios()
    if usuario.lower() == 'admin':
        print("\nErro: Este nome de usuário é reservado.")
        pausa()
        return

    for vol in lista_voluntarios:
        if vol[0].lower() == usuario.lower():
            print("\nErro: Este nome de usuário já está em uso.")
            pausa()
            return

    senha = input("Digite sua senha: ")
    resposta = input("Qual o nome do seu primeiro animal de estimação? ")

    with open(ARQUIVO_VOLUNTARIOS, "a", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow([usuario, senha, resposta])

    print("\nCadastro realizado com sucesso!")
    pausa()

def recuperar_senha_voluntario():
    limpar_tela()
    print("=== RECUPERAÇÃO DE SENHA (VOLUNTÁRIO) ===")
    usuario = input("Digite seu nome de usuário: ")

    if usuario.lower() == 'admin':
        print("\A senha de Administrador não pode ser recuperada por este sistema.")
        pausa()
        return

    lista_voluntarios = ler_voluntarios()
    usuario_encontrado = False

    for i, vol in enumerate(lista_voluntarios):
        if vol[0].lower() == usuario.lower():
            usuario_encontrado = True
            resposta_correta = vol[2]
            
            resposta_usuario = input("Qual o nome do seu primeiro animal de estimação? ")

            if resposta_usuario.lower() == resposta_correta.lower():
                nova_senha = input("Digite sua nova senha: ")
                lista_voluntarios[i][1] = nova_senha 
                
                salvar_voluntarios(lista_voluntarios)
                print("\nSenha atualizada com sucesso!")
            else:
                print("\nResposta de segurança incorreta.")
            
            break 

    if not usuario_encontrado:
        print("\nUsuário não encontrado.")
    
    pausa()

# --- MUDANÇA AQUI ---
def login():
    """Função principal de login, agora passa o 'username' para os menus."""
    print("=== SISTEMA DE PRODUTOS COLABORATIVOS ===")
    print("\n1 - Login")
    print("2 - Cadastrar-se como Voluntário")
    print("3 - Esqueci minha senha (Voluntário)")
    print("0 - Sair")
    opcao = input("\nEscolha: ")

    if opcao == "1":
        usuario = input("Usuário: ")
        senha = input("Senha: ")

        if usuario.lower() == "admin" and senha == "1234":
            menu_admin("admin") # Passa o nome "admin"
        elif verificar_login_voluntario(usuario, senha):
            menu_voluntario(usuario) # Passa o nome de usuário do voluntário
        else:
            print("Usuário ou senha incorretos!")
            pausa()
            
    elif opcao == "2":
        cadastrar_voluntario()

    elif opcao == "3":
        recuperar_senha_voluntario()

    elif opcao == "0":
        print("Saindo do sistema...")
        exit()

    else:
        print("Opção inválida!")
        pausa()


# ==== Funções de cadastro ====
def cadastrar_produto():
    limpar_tela()
    print("=== CADASTRO DE NOVO PRODUTO ===")
    nome = input("Nome do produto: ")

    produtos = ler_estoque()
    for linha in produtos:
        if linha[0].lower() == nome.lower():
            print("\nErro: Um produto com este nome já está cadastrado.")
            pausa()
            return

    descricao = input("Descrição do produto (ex: tipo, cor, tamanho): ")
    nova_linha = [nome, descricao, "0"] 

    with open(ARQUIVO_PRODUTOS, "a", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(nova_linha)

    print("\nProduto cadastrado com sucesso! O estoque inicial é 0.")
    pausa()

def cadastrar_doador():
    limpar_tela()
    print("=== CADASTRO DE DOADOR ===")
    nome = input("Nome do doador: ")

    doadores = ler_doadores()
    for linha in doadores:
        if linha[0].lower() == nome.lower():
            print("\nErro: Um doador com este nome já está cadastrado.")
            pausa()
            return
            
    contato = input("Contato (Telefone/Email): ")

    with open(ARQUIVO_DOADORES, "a", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow([nome, contato])

    print("\nDoador cadastrado com sucesso!")
    pausa()

def cadastrar_solicitante():
    limpar_tela()
    print("=== CADASTRO DE SOLICITANTE ===")
    nome = input("Nome do solicitante/Instituição: ")
    
    solicitantes = ler_solicitantes()
    for linha in solicitantes:
        if linha[0].lower() == nome.lower():
            print("\nErro: Um solicitante com este nome já está cadastrado.")
            pausa()
            return

    contato = input("Contato (Telefone/Endereço): ")

    with open(ARQUIVO_SOLICITANTES, "a", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow([nome, contato])

    print("\nSolicitante cadastrado com sucesso!")
    pausa()


# ==== Função de Paginação Genérica ====
def navegar_e_selecionar_item(titulo_pagina, lista_itens, config_colunas, mensagem_vazia):
    if not lista_itens:
        print(mensagem_vazia)
        pausa()
        return None

    itens_por_pagina = 10
    pagina_atual = 1
    total_paginas = math.ceil(len(lista_itens) / itens_por_pagina)

    while True:
        limpar_tela()
        print(f"=== {titulo_pagina} ===")
        print(f"\n--- Página {pagina_atual} de {total_paginas} ---")
        
        header_str = ""
        separator_str = ""
        for col in config_colunas:
            header_str += f"{col['header']:<{col['width']}} | "
            separator_str += "-" * col['width'] + "---"
        print(header_str)
        print(separator_str)

        inicio = (pagina_atual - 1) * itens_por_pagina
        fim = inicio + itens_por_pagina
        itens_pagina = lista_itens[inicio:fim]

        for item in itens_pagina:
            linha_str = ""
            for col in config_colunas:
                linha_str += f"{item[col['index']]:<{col['width']}} | "
            print(linha_str)
        print(separator_str)

        print(f"Digite o NOME ({config_colunas[0]['header']}) para selecionar.")
        if pagina_atual < total_paginas:
            print("1 - Próxima página")
        if pagina_atual > 1:
            print("2 - Página anterior")
        print("0 - Voltar/Cancelar")
        
        escolha = input("\nEscolha: ")

        if escolha == '1' and pagina_atual < total_paginas:
            pagina_atual += 1
        elif escolha == '2' and pagina_atual > 1:
            pagina_atual -= 1
        elif escolha == '0':
            return None
        else:
            nome_selecionado = escolha
            item_encontrado = False
            for item in lista_itens:
                 if item[0].lower() == nome_selecionado.lower():
                    item_encontrado = True
                    break
            
            if item_encontrado:
                return item[0] 
            else:
                print(f"'{nome_selecionado}' não é uma opção válida ou item inexistente.")
                pausa()


# ==== Funções de controle de estoque ====

def mostrar_estoque():
    config_produto = [
        {'header': 'Produto', 'index': 0, 'width': 20},
        {'header': 'Descrição', 'index': 1, 'width': 30},
        {'header': 'Qtd. Atual', 'index': 2, 'width': 10}
    ]
    navegar_e_selecionar_item(
        "VER ESTOQUE ATUAL", 
        ler_estoque(), 
        config_produto,
        "Nenhum produto cadastrado."
    )

# --- MUDANÇA AQUI ---
def registrar_doacao(username): # Aceita o usuário logado
    config_produto = [
        {'header': 'Produto', 'index': 0, 'width': 20},
        {'header': 'Descrição', 'index': 1, 'width': 30},
        {'header': 'Qtd. Atual', 'index': 2, 'width': 10}
    ]
    produto_nome = navegar_e_selecionar_item(
        "REGISTRO DE DOAÇÃO (1/3: Produto)", 
        ler_estoque(), 
        config_produto,
        "Nenhum produto cadastrado. Cadastre um produto primeiro."
    )
    if produto_nome is None: return

    try:
        quantidade_doada = int(input(f"Quantidade a adicionar para '{produto_nome}': "))
        if quantidade_doada <= 0:
            print("\nErro: A quantidade deve ser um número positivo.")
            pausa()
            return
    except ValueError:
        print("\nErro: Quantidade inválida. Use apenas números.")
        pausa()
        return

    config_doador = [
        {'header': 'Doador', 'index': 0, 'width': 30},
        {'header': 'Contato', 'index': 1, 'width': 20}
    ]
    doador_nome = navegar_e_selecionar_item(
        "REGISTRO DE DOAÇÃO (2/3: Doador)",
        ler_doadores(),
        config_doador,
        "Nenhum doador cadastrado. Cadastre um doador primeiro."
    )
    if doador_nome is None: return

    data_atual = date.today().strftime("%d/%m/%Y")

    produtos = ler_estoque() 
    for linha in produtos:
        if linha[0].lower() == produto_nome.lower():
            qtd_atual = int(linha[2])
            qtd_nova = qtd_atual + quantidade_doada
            linha[2] = str(qtd_nova) 
            break
            
    salvar_estoque(produtos)

    with open(ARQUIVO_DOACOES, "a", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        # --- MUDANÇA AQUI: Salva o 'username' no final ---
        # Estrutura: [Data(0), Produto(1), Qtd(2), Doador(3), Usuario(4)]
        writer.writerow([data_atual, produto_nome, quantidade_doada, doador_nome, username])

    print("\nDoação registrada e estoque atualizado com sucesso!")
    pausa()

# --- MUDANÇA AQUI ---
def registrar_retirada(username): # Aceita o usuário logado
    config_produto = [
        {'header': 'Produto', 'index': 0, 'width': 20},
        {'header': 'Descrição', 'index': 1, 'width': 30},
        {'header': 'Qtd. Atual', 'index': 2, 'width': 10}
    ]
    produto_nome = navegar_e_selecionar_item(
        "REGISTRO DE RETIRADA (1/3: Produto)", 
        ler_estoque(), 
        config_produto,
        "Nenhum produto cadastrado."
    )
    if produto_nome is None: return

    produtos = ler_estoque()
    estoque_suficiente = False

    for linha in produtos:
        if linha[0].lower() == produto_nome.lower():
            try:
                quantidade_retirada = int(input(f"Quantidade a retirar de '{linha[0]}': "))
                if quantidade_retirada <= 0:
                    print("\nErro: A quantidade deve ser um número positivo.")
                    pausa()
                    return

                qtd_atual = int(linha[2])
                
                if qtd_atual >= quantidade_retirada:
                    qtd_nova = qtd_atual - quantidade_retirada
                    linha[2] = str(qtd_nova) 
                    estoque_suficiente = True
                    break
                else:
                    print(f"\nErro: Estoque insuficiente.")
                    print(f"Disponível: {qtd_atual} | Solicitado: {quantidade_retirada}")
                    pausa()
                    return 
            except ValueError:
                print("\nErro: Quantidade inválida. Use apenas números.")
                pausa()
                return

    if not estoque_suficiente:
        print("\nErro: Não foi possível processar a retirada.")
        pausa()
        return

    config_solicitante = [
        {'header': 'Solicitante', 'index': 0, 'width': 30},
        {'header': 'Contato', 'index': 1, 'width': 20}
    ]
    solicitante_nome = navegar_e_selecionar_item(
        "REGISTRO DE RETIRADA (2/3: Solicitante)",
        ler_solicitantes(),
        config_solicitante,
        "Nenhum solicitante cadastrado. Cadastre um primeiro."
    )
    if solicitante_nome is None: return

    data_atual = date.today().strftime("%d/%m/%Y")
    
    salvar_estoque(produtos)

    with open(ARQUIVO_RETIRADAS, "a", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        # --- MUDANÇA AQUI: Salva o 'username' no final ---
        # Estrutura: [Data(0), Produto(1), Qtd(2), Solicitante(3), Usuario(4)]
        writer.writerow([data_atual, produto_nome, quantidade_retirada, solicitante_nome, username])

    print("\nRetirada registrada e estoque atualizado com sucesso!")
    pausa()


# ==== Relatórios ====
# --- MUDANÇA AQUI ---
def gerar_relatorios():
    limpar_tela()
    print("=== RELATÓRIOS ===")
    print("1 - Relatório de Doações (Transações)")
    print("2 - Relatório de Retiradas (Transações)")
    print("3 - Relatório de Estoque Atual")
    opcao = input("\nEscolha: ")

    if opcao == "1":
        print("\n=== RELATÓRIO DE DOAÇÕES ===")
        try:
            with open(ARQUIVO_DOACOES, "r", encoding="utf-8") as arquivo:
                reader = csv.reader(arquivo)
                # Adiciona a coluna Usuário
                print(f"{'Data':<12} | {'Produto':<20} | {'Quantidade':<10} | {'Doador':<20} | {'Usuário':<15}")
                print("-" * 88) # Aumenta o separador
                for linha in reader:
                    if linha:
                        # Estrutura: [Data(0), Produto(1), Qtd(2), Doador(3), Usuario(4)]
                        print(f"{linha[0]:<12} | {linha[1]:<20} | {linha[2]:<10} | {linha[3]:<20} | {linha[4]:<15}")
        except FileNotFoundError:
            print("Nenhuma doação registrada.")
            
    elif opcao == "2":
        print("\n=== RELATÓRIO DE RETIRADAS ===")
        try:
            with open(ARQUIVO_RETIRADAS, "r", encoding="utf-8") as arquivo:
                reader = csv.reader(arquivo)
                # Adiciona a coluna Usuário
                print(f"{'Data':<12} | {'Produto':<20} | {'Quantidade':<10} | {'Solicitante':<20} | {'Usuário':<15}")
                print("-" * 88) # Aumenta o separador
                for linha in reader:
                    if linha:
                        # Estrutura: [Data(0), Produto(1), Qtd(2), Solicitante(3), Usuario(4)]
                        print(f"{linha[0]:<12} | {linha[1]:<20} | {linha[2]:<10} | {linha[3]:<20} | {linha[4]:<15}")
        except FileNotFoundError:
            print("Nenhuma retirada registrada.")
            
    elif opcao == "3":
        config_produto = [
            {'header': 'Produto', 'index': 0, 'width': 20},
            {'header': 'Descrição', 'index': 1, 'width': 30},
            {'header': 'Qtd. Atual', 'index': 2, 'width': 10}
        ]
        navegar_e_selecionar_item(
            "RELATÓRIO DE ESTOQUE ATUAL", 
            ler_estoque(), 
            config_produto,
            "Nenhum produto cadastrado."
        )
    else:
        print("Opção inválida!")
        
    if opcao == '1' or opcao == '2':
        pausa()

# ==== Menus principais ====
# --- MUDANÇA AQUI ---
def menu_admin(username): # Aceita o 'username'
    while True:
        limpar_tela()
        print(f"=== MENU ADMINISTRADOR (Logado como: {username}) ===") # Mostra quem está logado
        print("1 - Cadastrar Produto")
        print("2 - Cadastrar Doador")
        print("3 - Cadastrar Solicitante")
        print("4 - Registrar Doação")
        print("5 - Registrar Retirada")
        print("6 - Ver Estoque Atual")
        print("7 - Relatórios")
        print("0 - Sair (Logout)")

        opcao = input("\nEscolha: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            cadastrar_doador()
        elif opcao == "3":
            cadastrar_solicitante()
        elif opcao == "4":
            registrar_doacao(username) # Passa o 'username'
        elif opcao == "5":
            registrar_retirada(username) # Passa o 'username'
        elif opcao == "6":
            mostrar_estoque()
        elif opcao == "7":
            gerar_relatorios()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")
            pausa()

# --- MUDANÇA AQUI ---
def menu_voluntario(username): # Aceita o 'username'
    while True:
        limpar_tela()
        print(f"=== MENU VOLUNTÁRIO (Logado como: {username}) ===") # Mostra quem está logado
        print("1 - Registrar Doação")
        print("2 - Registrar Retirada")
        print("3 - Ver Estoque Atual")
        print("0 - Sair (Logout)")

        opcao = input("\nEscolha: ")

        if opcao == "1":
            registrar_doacao(username) # Passa o 'username'
        elif opcao == "2":
            registrar_retirada(username) # Passa o 'username'
        elif opcao == "3":
            mostrar_estoque()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")
            pausa()

# ==== Início do programa ====
if __name__ == "__main__":
    while True:
        limpar_tela()
        login()