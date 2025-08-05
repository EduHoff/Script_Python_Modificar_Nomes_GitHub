pathIn = "in.txt"
pathOut = "out.txt"

try:
    with open(pathIn, "r") as In:
        linhas = In.readlines()

    with open(pathOut, "w") as Out:
        for linha in linhas:
            linha = linha.strip()
            prefixo = linha[:-10]
            data = linha[-10:]
            dia, mes, ano = data.split(".")
            novo_nome = f"{prefixo}{ano}.{mes}.{dia}"
            Out.write(novo_nome + "\n")
except:
    print("Algo deu errado!")
finally:
    In.close()
    Out.close()