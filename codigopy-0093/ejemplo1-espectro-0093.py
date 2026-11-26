
# =====================================================
# EJEMPLO 1: ESTRUCTURAS BINARIAS SIMULADAS
# =====================================================

import matplotlib.pyplot as plt
from funciones_frecuencia_0093 import (
    cargar_imagen,
    obtener_espectro,
    guardar_grafica
)
## PEDRO MARTINEZ 0093
# 1. Cargar imagen
imagen = cargar_imagen()

# 2. Calcular espectro
espectro = obtener_espectro(imagen)

# 3. Mostrar información
print("--- EJEMPLO 1 ---")
print("Estructuras binarias simuladas cargadas.")
print(f"Dimensiones: Alto={imagen.shape[0]}, Ancho={imagen.shape[1]}")

# 4. Crear gráficas
figura, ejes = plt.subplots(1, 2, figsize=(12, 6))

# 5. Imagen original
ejes[0].imshow(imagen, cmap="gray")
ejes[0].set_title("Estructuras Binarias Simuladas 0093")
ejes[0].axis("off")

# 6. Espectro de frecuencia
ejes[1].imshow(espectro, cmap="gray")
ejes[1].set_title("Espectro de Frecuencia 0093")
ejes[1].axis("off")

plt.tight_layout()
print("PEDRO MARTINEZ 0093")

# 7. Guardar imagen
guardar_grafica(figura, "01_estructuras_binarias_0093.png")

# 8. Mostrar gráfica
plt.show()

print("PROCESAMIENTO FINALIZADO 0093")
