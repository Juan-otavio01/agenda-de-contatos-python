
lista_contato = []

def adicionar_contato(lista_contato, nome, telefone, email ):
   
    contato = {
               "nome": nome, 
               "telefone": telefone,
               "email": email,
               "favorito": False
               }
    
    lista_contato.append(contato)
    print(f"O contato de {nome} foi adicionado com sucesso!")
    

def ver_lista_contato(lista_contato):
    for indice, contato in enumerate(lista_contato, start= 1):
        print(f"\n{indice}. {contato['nome']}")
        print(f"Telefone: {contato['telefone']}")
        print(f"Email: {contato['email']}")
        print(f"Favorito: {contato['favorito']}")
        
        
def editar_contato(lista_contato, indice, novo_nome, novo_numero, novo_email):
    
    indice_ajustado = int(indice) - 1
    
    if indice_ajustado >= 0 and indice_ajustado < len(lista_contato):
        lista_contato[indice_ajustado]["nome"] = novo_nome
        lista_contato[indice_ajustado]["telefone"] = novo_numero
        lista_contato[indice_ajustado]["email"] = novo_email
        
        print("\nContato editado com sucesso!")

        print(lista_contato)
        
    else:
        print("Contato inexistente")
    
    
def favoritar_contato(lista_contato, indice):
    
    indice_ajustado = int(indice) - 1

    if indice_ajustado >= 0 and indice_ajustado < len(lista_contato):
        lista_contato[indice_ajustado]["favorito"] = True
        
        print("Contato favoritado com sucesso")
        print(lista_contato[indice_ajustado])
        
    else: 
        print("Contato inexistente!")
        
def contatos_favoritos(lista_contato):
     
    contador_favoritos = 0
     
    for indice, contato in enumerate(lista_contato):  
       
        if lista_contato [indice] ["favorito"] == True:
            print(contato) 
            contador_favoritos += 1 
        
    
    if contador_favoritos == 0:
            print("Nenhum contato favoritado")

def excluir_contato(lista_contato, indice):
    
    indice_ajustado = int(indice) - 1
    
    if indice_ajustado >= 0 and indice_ajustado < len(lista_contato):
        del lista_contato[indice_ajustado]
        print("Contato excluido com sucesso!")
        print(f"Lista atualizada: \n{lista_contato}")
        
    else:
        print("Contato inexistente!")
        
        
while True:
    print('\n=============AGENDA DE CONTATOS=============')
    print('\n1. Adicionar um contato')
    print("2. Ver lista de contato")
    print("3. Editar contato")
    print("4. Favoritar contato")
    print("5. Ver lista de contato favorito")
    print("6. Excluir contato")
    print("7. Sair")
    
    escolha = input("Digite a sua escolha ")
    
    #Adicionando um novo contato
    if escolha == "1":
        
        nome = input("\nDigite o nome do seu contato: ")
        telefone = input("Digite o número de telefone: ")
        email = input("Digite o email: ")
    

        adicionar_contato(lista_contato, nome, telefone, email)
        
    elif escolha == "2":
        ver_lista_contato(lista_contato)
   
    elif escolha == "3":
        ver_lista_contato(lista_contato)
        indice = input("Qual contato deseja alterar? ")
        novo_nome = input("Digite o novo nome: ")
        novo_numero = input("Digite o novo numero: ")
        novo_email = input("Digite o novo email: ")
        
        editar_contato(lista_contato, indice, novo_nome, novo_numero,novo_email )
        
    elif escolha == "4":
        ver_lista_contato(lista_contato)
        
        indice = input("Qual contato deseja favoritar: ")
        
        favoritar_contato(lista_contato, indice)    
    
    elif escolha == "5":
        contatos_favoritos(lista_contato)
    
    elif escolha == "6":
        ver_lista_contato(lista_contato)
        indice = input("Qual contato você deseja excluir: ")
        
        excluir_contato(lista_contato, indice)
        
    
    #Sair do programa
    elif escolha == "7":
        break