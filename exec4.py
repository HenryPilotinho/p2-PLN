def plotar_top_palavras(tokens, top_n=5):
    contagem = Counter(tokens)
    

    mais_comuns = contagem.most_common(top_n)
    
    palavras = [item[0] for item in mais_comuns]
    frequencias = [item[1] for item in mais_comuns]
    

    plt.figure(figsize=(10, 5))
    plt.bar(palavras, frequencias, color='skyblue')
    plt.xlabel('Radicais (Stems)')
    plt.ylabel('Frequência')
    plt.title(f'Top {top_n} Termos mais Frequentes')
    plt.show()

plotar_top_palavras(tokens_processados)