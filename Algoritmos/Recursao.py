def procure_pela_chave(caixa):
    for item in caixa:
        if isinstance(item, list):
            achou = procure_pela_chave(item)
            if achou:
                return True
        elif item == "CHAVE":
            print("achei a chave!")
            return True
    return False
if __name__ == "__main__":
    # estrutura de caixas (listas) aninhadas
    minhas_caixas = ["papel",["moeda", ["botao", "CHAVE"], "caneta"], "nota"]

    resultado = procure_pela_chave(minhas_caixas)
    print("Resultado da busca:", resultado)
