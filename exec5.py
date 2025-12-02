import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense
from tensorflow.keras.utils import to_categorical

# Corpus fornecido
corpus = [
    "eu gosto de aprender",
    "eu gosto de programar",
    "eu estudo processamento de linguagem",
    "estou aprendendo redes neurais"
]


tokenizer = Tokenizer()


tokenizer.fit_on_texts(corpus)


total_words = len(tokenizer.word_index) + 1  
print("Vocabulário:", tokenizer.word_index)
print("Total de palavras:", total_words)