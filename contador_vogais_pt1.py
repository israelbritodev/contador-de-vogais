# Contador de vogais em uma palavra usando funções

# função para contar vogais
def contador_vogais(p_palavra):
  resultado = 0
  for letra in p_palavra.lower():
    if(letra == "a"):
      resultado += 1
    elif(letra == "e"):
      resultado += 1
    elif(letra == "i"):
      resultado += 1
    elif(letra == "o"):
      resultado += 1
    elif(letra == "u"):
      resultado += 1
  return resultado


v_palavra = input()
resultado_contagem = contador_vogais(v_palavra)


print(f"A quantidade de vogais em {v_palavra} é {resultado_contagem}")