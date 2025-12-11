# Dessa vez, faça um programa que utilize um dicionário para 
# contar a quantidade de cada vogal em uma palavra fornecida pelo usuário.
def contador_vogais(p_palavra):
  dic_vogais = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
  for letra in p_palavra.lower():
    if(letra == "a"):
      dic_vogais['a'] += 1
    elif(letra == "e"):
      dic_vogais['e'] += 1
    elif(letra == "i"):
      dic_vogais['i'] += 1
    elif(letra == "o"):
      dic_vogais['o'] += 1
    elif(letra == "u"):
      dic_vogais['u'] += 1
  return dic_vogais


v_palavra = input()
print(contador_vogais(v_palavra))
