#CÁLCULO DE MÉDIA DE NOTAS

print("PORTAL DO ALUNO FIAP")
nome = input("Digite seu nome completo: ")
matricula = int(input("Digite o número de sua matrícula: "))

print(f"Olá {nome}! Seja bem-vindo ao portal do aluno FIAP") 
consultas = int(input("Digite 1 se deseja visualizar o boletim ou digite 2 se deseja visualizar os comunicados:"))
if consultas == 1:
    print("Boletim de notas")
    media1 = float(input("Digite sua média do primeiro semestre: "))
    media2 = float(input("Digite sua média do segundo semestre: "))
    media = (media1 + media2) /2
    if media >= 6:
      print(f"Sua média em python é {media:.1f}! \nParabéns {nome}, você foi aprovado!")
    else:
      print(f"Sua média em python é {media:.1f}, sendo inferior à 6.0! Portanto {nome}, você está reprovado! \nFique atento ao calendário de recuperação final!")

elif consultas == 2:
    print("Comunicados semanais! \nA semana do dia 09/09 será necessário que cada aluno cadastre sua facial para adentrar à FIAP! Nesse momento nossa preocupação é o fácil acesso dos alunos! \n Atenciosamente a coordenação!") 




      

