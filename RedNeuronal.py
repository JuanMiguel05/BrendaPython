import tensorflow as tf
import numpy as np

# Datos de entrenamiento
# X = números
X = np.array([1,2,3,4,5,6,7,8,9,10])

# Y = resultado esperado
# 0 si es menor o igual a 5
# 1 si es mayor a 5
Y = np.array([0,0,0,0,0,1,1,1,1,1])

# Crear modelo de red neuronal
modelo = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=[1], activation='sigmoid')
])

# Compilar modelo
modelo.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Entrenar modelo
modelo.fit(X, Y, epochs=200)

# Probar la red
numero = np.array([7])
prediccion = modelo.predict(numero)

print("Predicción:", prediccion)