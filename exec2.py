import re
import matplotlib.pyplot as plt
from collections import Counter
from nltk.stem import RSLPStemmer 
import nltk

def limpar_texto(texto):
    
    texto_limpo = re.sub(r'[^\w\s]', '', texto) 
    texto_limpo = re.sub(r'\d+', '', texto_limpo) 
    texto_limpo = re.sub(r'\s+', ' ', texto_limpo).strip()
    return texto_limpo

def normalizar_tokenizar(texto):
    texto_lower = texto.lower()
    tokens = texto_lower.split()
    return tokens

def remover_stopwords(tokens):
    stopwords_pt = {
        'os', 'de', 'o', 'a', 'as', 'e', 'mas', 'ainda', 'há', 
        'muito', 'muitos', 'mais', 'estão', 'são', 'do', 'da'
    }
    tokens_filtrados = [word for word in tokens if word not in stopwords_pt]
    return tokens_filtrados

def aplicar_stemming(tokens):
    stemmer = RSLPStemmer()
    tokens_stemmed = [stemmer.stem(word) for word in tokens]
    return tokens_stemmed

def pipeline_pln(texto_bruto):
    texto_limpo = limpar_texto(texto_bruto)
    tokens = normalizar_tokenizar(texto_limpo)
    tokens_sem_stop = remover_stopwords(tokens)
    tokens_finais = aplicar_stemming(tokens_sem_stop)
    return tokens_finais

texto_original = "Os sistemas de inteligência artificial estão transformando o mercado! A área de PLN cresce rapidamente, mas ainda há muitos desafios. Ferramentas modernas permitem análise de sentimentos, classificação e muito mais..."

tokens_processados = pipeline_pln(texto_original)