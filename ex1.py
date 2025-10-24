# Abre o arquivo no modo ’w’ ( write / escrita )
with open (" meu_diario .txt ", "w") as diario :
    diario . write ("Hoje , 03 de outubro de 2025 , comecei meu diario digital .\n")

print (" Arquivo ’meu_diario .txt ’ criado com sucesso !")

try:
 # Abre o arquivo no modo ’r’ ( read / leitura )
     with open (" meu_diario .txt ", "r") as diario :
            conteudo = diario . read ()
     print (" --- Conteudo do Diario ---")
     print ( conteudo )
except FileNotFoundError :
     print ("O arquivo ’meu_diario .txt ’ ainda nao existe . Rode o exercicio 1 primeiro .") 

