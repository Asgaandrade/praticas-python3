#Relembrando um pouco de Python3
#Nesse arquivo vou trabalhar com a base, entras e saídas (input and print) e variáveis.
#Além de ir trabalhando com o Git e GitHub para controle de versões.

#Recebendo entradas do usuário via terminal:
userNome = input("Nome: ")
userCargo = input("Cargo: ")
userSetor = input("Setor: ")
tipoChamado = input("Informe o tipo de chamado [Rede/Local]: ")
nivelPrioridade = input("Informe o nível de prioridade \n1 - Normal\n2 - Urgente\n3 - Prioritário\n: ")

#Exibindo saída, conforme dados de entrada:
print("\nFICHA DE CHAMADO")
print(f"NOME: {userNome}")
print(f"CARGO: {userCargo}")
print(f"SETOR: {userSetor}")
print(f"T/CHAMADO: {tipoChamado}")
print(f"N/PRIORIDADE: {nivelPrioridade}")

print(f"\nINFO: {userNome}, seu chamado está sendo processado. O técnico responsável entrara em contato em até 24 horas.")

