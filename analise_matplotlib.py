import numpy as np 
from matplotlib import pyplot as plt 

data = np.loadtxt('teste-tyto.txt', delimiter=" ")

x = data[:, 0]
y_raw = data[:, 1]

y = -4.51e-3 * y_raw + 37900

s = (x - x[0]) / 1000

#empuxo:

mask = x > 5

tempo = s[mask]
empuxo = x[mask]


window = 50
empuxo_suave = np.convolve(x, np.ones(window)/window, mode='same')

plt.plot(tempo, empuxo_suave)
plt.xlabel('Tempo [s]')
plt.ylabel('Empuxo [N]')
plt.title('Empuxo do Tyto (filtrado)')
plt.grid()

#plt.plot(x, y)
#plt.xlabel('Tempo [ms]')
#plt.ylabel('Empuxo')
#plt.title('Empuxo do Tyto')

plt.show()