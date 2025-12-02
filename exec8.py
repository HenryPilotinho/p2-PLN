import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense
from tensorflow.keras.utils import to_categorical



history = model.fit(X, y, epochs=100, verbose=1)


loss_final = history.history['loss'][-1]
acc_final = history.history['accuracy'][-1]

print(f"\n--- Resultado Final ---")
print(f"Loss Final: {loss_final:.4f}")
print(f"Acurácia Final: {acc_final:.4f}")