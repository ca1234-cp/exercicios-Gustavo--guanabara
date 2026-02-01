import numpy as np
notas = np.array([[90,85,70,100]])
pesos = np.array([[0.2,0.2,0.3,0.3]])
media = np.inner(notas, pesos)
print(media)