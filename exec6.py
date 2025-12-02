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

input_sequences = []

for line in corpus:
    token_list = tokenizer.texts_to_sequences([line])[0]
   
    for i in range(1, len(token_list)):
        n_gram_sequence = token_list[:i+1]
        input_sequences.append(n_gram_sequence)


max_sequence_len = max([len(x) for x in input_sequences])
input_sequences = np.array(pad_sequences(input_sequences, maxlen=max_sequence_len, padding='pre'))


X = input_sequences[:, :-1]
labels = input_sequences[:, -1]


y = to_categorical(labels, num_classes=total_words)

print("\nExemplo de sequência X (entrada):", X[0])
print("Exemplo de label y (saída one-hot):", y[0])