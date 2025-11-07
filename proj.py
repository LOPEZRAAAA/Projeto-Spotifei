import os
#import os especialmente para path e remove em arquivos e curtidas
lista_descurtidas = [] 
total_descurtidas = [] 
total_curtidas = [] 
lista_playlists = [] 
lista_curtidas = [] 
def menu():    
    print("Bem-vindo ao sistema de cadastro!") # o menu sera usado na main q fara c q ele seja associado a um input e mostre no terminal    
    print("1. Cadastrar usuário")     
    print('2. Login de usuário')     
    print("3. Sair")
def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            login_usuario()
        elif opcao == "3":
            print("Saindo do sistema...")
            break    
        else:
            print("Opção inválida. Tente novamente.") 
def menu_2():
    print('-----------------------------------')
    with open("musicas.txt", "r") as arquivo:
        musicas = arquivo.readlines()
        print('Aqui estão as músicas disponíveis: ')
    for linha in musicas:
        nome, artista, ano, album = linha.strip().split(",")
        print(nome)
    print('-----------------------------------')
    print("1. Buscar músicas por nome")
    print("2. Listar informações de músicas buscadas")
    print("3. Curtir e descurtir músicas")
    print("4. Gerenciar Playlists")
    print("5. Visualizar Histórico")
    print("6. Voltar")
def main_2(nome_usuario):
    while True:
        menu_2()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            buscar_musica(nome_usuario)
        elif opcao == "2":
            ver_info(nome_usuario)
        elif opcao == "3":
            curtir_musicas(nome_usuario)
        elif opcao == "4":
            main_playlist(nome_usuario)
        elif opcao == "5":
            main_historico(nome_usuario)
        elif opcao == '6':
            print("Salvando dados e voltando ao menu principal...")
            main()
        else:
            print("Opção inválida. Tente novamente.")
def cadastrar_usuario():
    nome_usuario = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")
    with open("usuarios.txt", "r") as usuarios:
        for linha in usuarios:
            usuario, senha_existente = linha.strip().split(",")
            if usuario == nome_usuario:
                print("Esse nome de usuário já existe. Tente outro.")
                return
    with open("usuarios.txt", "a") as arquivo:
        arquivo.write(f"{nome_usuario},{senha}\n")
    print("Usuário cadastrado com sucesso!")
def login_usuario():
    nome_usuario = input("Digite seu usuário: ")
    senha = input("Digite sua senha: ")
    with open("usuarios.txt", "r") as arquivo:
        usuarios = arquivo.readlines()
    for usuario in usuarios:
        partes = usuario.strip().split(",")
        if len(partes) != 2:
        #linhas malsformadas, sem virgulas ou mais elementos vao ser desconsideradas
            continue
        nome_arquivo, senha_arquivo = partes
        if nome_usuario == nome_arquivo and senha == senha_arquivo:
            print("Bem-vindo(a)!")
            main_2(nome_usuario)
    else:
        print("Usuário ou senha incorretos.")
def buscar_musica(nome_usuario):
    musica = input("Digite a música que deseja buscar: ")
    with open("musicas.txt", "r") as arquivo:
        musicas = arquivo.readlines()
    for linha in musicas:
        nome, artista, ano, album = linha.strip().split(",")
        if musica.lower() == nome.lower():
            print(f'Musica: {nome}, Artista: {artista}, Ano: {ano}, Álbum: {album}')
            with open(f'buscar{nome_usuario}.txt', "a") as usuario_arquivo: 
                usuario_arquivo.write(f"{nome},{artista},{ano},{album}\n")
            while True:
                registro = input('Deseja buscar outra música? (s/n) ')
                if registro.lower() == 's':
                    return buscar_musica(nome_usuario)
                elif registro.lower() == 'n':
                    break
                else:
                    print('Opção Inválida. Tente novamente.')
    else:
        print('Música Inválida. Tente novamente.')
        return

def ver_info(nome_usuario):
    with open(f"buscar{nome_usuario}.txt", "r") as arquivo:
        musicas = arquivo.readlines()
        print(f'Aqui estão todas as musicas que você buscou: ')
    for linha in musicas:
        nome, artista, ano, album = linha.strip().split(",")
        print(f"Música: {nome}\nArtista: {artista}\nAno: {ano}\nÁlbum: {album}")

def curtir_musicas(nome_usuario):
    coud = input('Você deseja curtir ou descurtir uma música? ').strip().lower()
    if coud == 'curtir':
        curtir = input('Qual música deseja curtir? ').strip()
        with open('musicas.txt', 'r') as arquivo:
            musicas = [linha.strip().split(',')[0].lower() for linha in arquivo]
        if curtir.lower() not in musicas:
            print('Essa música não está cadastrada.')
            return
        nome_arquivo = f'curtida_{nome_usuario}.txt'
        try:
            with open(nome_arquivo, 'r') as usuario_arquivo:
                curtidas = [linha.strip().lower() for linha in usuario_arquivo]
        except FileNotFoundError:
            curtidas = []
        if curtir.lower() in curtidas:
            print('Essa música já foi curtida. Tente outra.')
        else:
            with open(nome_arquivo, 'a') as usuario_arquivo:
                usuario_arquivo.write(f'{curtir}\n')
                print('Música curtida com sucesso!')
        curtida = input('Deseja curtir outra música? (s/n) ').strip().lower()
        if curtida == 's':
            return curtir_musicas(nome_usuario)

    elif coud == 'descurtir':
        descurtir = input('Qual música deseja descurtir? ').strip()
        with open('musicas.txt', 'r') as arquivo:
            musicas = [linha.strip().split(',')[0].lower() for linha in arquivo]
        if descurtir.lower() not in musicas:
            print('Essa música não está cadastrada.')
            return

        arquivo_curtidas = f'curtida_{nome_usuario}.txt'
        try:
            with open(arquivo_curtidas, 'r') as f:
                curtidas = [linha.strip() for linha in f]
        except FileNotFoundError:
            print('Você ainda não curtiu nenhuma música.')
            return

        if descurtir.lower() not in [m.lower() for m in curtidas]:
            print('Você só pode descurtir músicas que já curtiu.')
            return

        curtidas = [musica for musica in curtidas if musica.lower() != descurtir.lower()]
        with open(arquivo_curtidas, 'w') as f:
            for musica in curtidas:
                f.write(f'{musica}\n')

        nome_arquivo = f'descurtida_{nome_usuario}.txt'
        try:
            with open(nome_arquivo, 'r') as usuario_arquivo:
                descurtidas = [linha.strip().lower() for linha in usuario_arquivo]
        except FileNotFoundError:
            descurtidas = []

        if descurtir.lower() in descurtidas:
            print('Essa música já foi descurtida anteriormente.')
        else:
            with open(nome_arquivo, 'a') as usuario_arquivo:
                usuario_arquivo.write(f'{descurtir}\n')
            print('Música descurtida com sucesso!')

        descurtida = input('Deseja descurtir outra música? (s/n) ').strip().lower()
        if descurtida == 's':
            return curtir_musicas(nome_usuario)
        elif descurtida == 'n':
            print('Voltando ao menu anterior...')
            return
        else:
            print('Opção inválida. Retornando ao menu de curtidas.')
        return
def escolha_playlist(nome_usuario):
    print('1. Criar Playlist')
    print('2. Editar Playlist')
    print('3. Excluir Playlist')
    print('4. Voltar')
    while True:
        escolher = input('Escolha uma opção: ')
        if escolher == '1':
            criar_playlist(nome_usuario) 
        elif escolher == '2':
            editar_playlist(nome_usuario)
        elif escolher == '3':
            deletar_playlist(nome_usuario)
        elif escolher == '4':
            print('Voltando...')
            main_2(nome_usuario)
            break
        else:
            print('Opção Inválida. Tente Novamente.') 

def criar_playlist(nome_usuario):
    nome_playlist = input("Digite o nome da nova playlist: ").strip()
    nome_arquivo = f"playlist_{nome_usuario}_{nome_playlist}.txt"
    if os.path.exists(nome_arquivo):
        print("Essa playlist já existe.")
        return
    open(nome_arquivo, "w").close()
    with open("musicas.txt", "r") as arquivo:
        musicas_disponiveis = [linha.strip().split(",")[0].lower() for linha in arquivo]
    while True:
        musica = input("Digite o nome da música para adicionar (ou 'sair' para encerrar): ").strip().lower()
        if musica == 'sair':
            return escolha_playlist(nome_usuario)
        if musica not in musicas_disponiveis:
            print("Essa música não está cadastrada.")
            continue
        with open(nome_arquivo, "r") as playlist_file:
            musicas_adicionadas = [linha.strip().lower() for linha in playlist_file]
        if musica in musicas_adicionadas:
            print("Essa música já foi adicionada à playlist.")
            continue
        with open(nome_arquivo, "a") as playlist_file:
            playlist_file.write(f"{musica}\n")
        print("Música adicionada com sucesso!")
def escolha_playlist(nome_usuario):
    # Menu simples para poder separar a decisão do usuário de escolher o que quer fazer com a playlist
    print('1. Criar Playlist')
    print('2. Editar Playlist')
    print('3. Excluir Playlist')
    print('4. Voltar')
    while True:
        escolher = input('Escolha uma opção: ')
        if escolher == '1':
            criar_playlist(nome_usuario) 
        elif escolher == '2':
            editar_playlist(nome_usuario)
        elif escolher == '3':
            deletar_playlist(nome_usuario)
        elif escolher == '4':
            print('Voltando...')
            main_2(nome_usuario)
            break
        else:
            print('Opção Inválida. Tente Novamente.')

def criar_playlist(nome_usuario):
    # O strip nesse caso serve para anular qualquer espaço ou erro de digitação informal, como um espaço no início ou final da palavra
    nome_playlist = input("Digite o nome da nova playlist: ").strip()
    nome_arquivo = f"playlist_{nome_usuario}_{nome_playlist}.txt"
    if os.path.exists(nome_arquivo):
        print("Essa playlist já existe.")
        return
    # Cria o arquivo da playlist
    open(nome_arquivo, "w").close()
    # Lê todas as músicas disponíveis
    with open("musicas.txt", "r") as arquivo:
        musicas_disponiveis = [linha.strip().split(",")[0].lower() for linha in arquivo]
    while True:
        musica = input("Digite o nome da música para adicionar (ou 'sair' para encerrar) ").strip().lower()
        if musica == 'sair':
            # Vai sair direto para o menu de playlists
            return escolha_playlist(nome_usuario)
        if musica not in musicas_disponiveis:
            print("Essa música não está cadastrada.")
            continue
        # Verifica se a música já foi adicionada
        with open(nome_arquivo, "r") as playlist_file:
            musicas_adicionadas = [linha.strip().lower() for linha in playlist_file]
        if musica in musicas_adicionadas:
            print("Essa música já foi adicionada à playlist.")
            continue
        # Adiciona a música
        with open(nome_arquivo, "a") as playlist_file:
            playlist_file.write(f"{musica}\n")
        print("Música adicionada com sucesso!")

def editar_playlist(nome_usuario):
    nome_playlist = input("Digite o nome da playlist que deseja editar: ").strip()
    nome_arquivo = f"playlist_{nome_usuario}_{nome_playlist}.txt"
    if not os.path.exists(nome_arquivo):
        print("Essa playlist não existe.")
        return escolha_playlist(nome_usuario)
    print("Opções de edição:")
    print("1. Mudar nome da playlist")
    print("2. Remover música da playlist")
    escolha = input("Escolha uma opção: ").strip()
    if escolha == "1":
        novo_nome = input("Digite o novo nome para a playlist: ").strip()
        novo_arquivo = f"playlist_{nome_usuario}_{novo_nome}.txt"
        os.rename(nome_arquivo, novo_arquivo)
        print("Nome da playlist alterado com sucesso.")
        return escolha_playlist(nome_usuario)
    elif escolha == "2":
        with open(nome_arquivo, "r") as arquivo:
            musicas = arquivo.read().splitlines()
        if not musicas:
            print("A playlist está vazia.")
            return
        print("Músicas na playlist:")
        numero = 1
        for musica in musicas:
            print(f"{numero}. {musica}")
            numero += 1
        remover = input("Digite o nome da música que deseja remover: ").strip()
        if remover not in musicas:
            print("Essa música não está na playlist.")
            return editar_playlist(nome_usuario)
        else:
            musicas.remove(remover)
            with open(nome_arquivo, "w") as arquivo:
                for musica in musicas:
                    arquivo.write(f"{musica}\n")
            print("Música removida com sucesso.")
            return escolha_playlist(nome_usuario)
    else: 
        print("Opção inválida.")
        return editar_playlist(nome_usuario)

def deletar_playlist(nome_usuario):
    nome_playlist = input("Digite o nome da playlist que deseja deletar: ").strip()
    nome_arquivo = f"playlist_{nome_usuario}_{nome_playlist}.txt"
    if not os.path.exists(nome_arquivo):
        print("Essa playlist não existe.")
        return deletar_playlist(nome_usuario)
    # O os.remove irá ajudar a remover e deletar o arquivo existente do diretório com mais facilidade
    os.remove(nome_arquivo)
    print("Playlist deletada com sucesso.")
    return escolha_playlist(nome_usuario) 

def add_musica(nome_usuario):
    nome_playlist = input('Digite o nome da playlist: ')
    nome_arquivo = f"playlist_{nome_usuario}_{nome_playlist}.txt"
    if not os.path.exists(nome_arquivo):
        print("Essa playlist não existe.")
        return
    musica = input('Digite o nome da música que deseja adicionar: ')
    with open("musicas.txt", "r") as arquivo:
        musicas = arquivo.readlines()
    for linha in musicas:
        nome, artista, ano, album = linha.strip().split(",")
        if musica.lower() == nome.lower():
            with open(nome_arquivo, "r") as arquivo:
                musicass = arquivo.readlines()
                # Corrigido aqui: remove espaços e quebras de linha
                if any(musica.lower() == m.strip().lower() for m in musicass):
                    print('Essa música já foi adicionada à playlist.')
                    return
                else:
                    with open(nome_arquivo, "a") as arquivo:
                        arquivo.write(f"{musica}\n")
                        print('Música adicionada com sucesso!')
                        adicionar = input('Deseja adicionar outra música? (s/n) ')
                        if adicionar.lower() == 's':
                            return add_musica(nome_usuario)
                        elif adicionar.lower() == 'n':
                            break                     
                        else:
                            print('Opção Inválida. Tente novamente.')
            return
    else:
        print('Essa música não existe. Tente novamente.')
        return
def hist_curtidas(nome_usuario):
    with open(f"curtida_{nome_usuario}.txt", "r") as arquivo:
        musicas = arquivo.readlines()
    print('Aqui estão todas as músicas que você já curtiu: ')
    for linha in musicas:
        curtidas = linha.strip()
        print(f"- {curtidas}")

def hist_descurtidas(nome_usuario):
    with open(f"descurtida_{nome_usuario}.txt", "r") as arquivo:
        musicas = arquivo.readlines()
    print('Aqui estão todas as músicas que você já descurtiu: ')
    for linha in musicas:
        descurtidas = linha.strip()
        print(f"- {descurtidas}")

def menu_playlist(nome_usuario):
    print('1. Criar, editar ou excluir Playlists.')
    print('2. Adicionar Músicas')
    print('3. Voltar')

def main_playlist(nome_usuario):
    while True:
        menu_playlist(nome_usuario) 
        opcao = input('Escolha uma opção: ')
        if opcao == '1':
            escolha_playlist(nome_usuario)
        elif opcao == '2':
            add_musica(nome_usuario)
        elif opcao == '3':
            print('Voltando...')
            break
        else:
            print('Opção Inválida. Tente Novamente.')

def menu_historico(nome_usuario):
    print('1. Visualizar músicas curtidas')
    print('2. Visualizar músicas descurtidas')
    print('3. Voltar')

def main_historico(nome_usuario):
    while True:
        menu_historico(nome_usuario)
        opcao = input('Escolha uma opção: ')
        if opcao == '1':
            hist_curtidas(nome_usuario)
        elif opcao == '2':
            hist_descurtidas(nome_usuario)
        elif opcao == '3':
            print('Voltando...')
            break
        else:
            print('Opção Inválida. Tente Novamente.')

if __name__ == "__main__":
    main()