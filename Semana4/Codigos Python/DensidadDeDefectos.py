#Enlace del Colab https://colab.research.google.com/drive/1zHJ93iaLeqjpmF_cTdM2yZNIaEsWMDlQ?usp=sharing
import matplotlib.pyplot as plt

modulos = ['Módulo Tareas', 'Módulo Usuario', 'Módulo Notif.', 'Módulo Sync']
defectos = [25, 12, 38, 8]
kloc = [1.1, 0.9, 1.8, 0.6]
densidad = [d/k for d, k in zip(defectos, kloc)]

plt.bar(modulos, densidad, color='salmon')
plt.title('Densidad de defectos por módulo (defectos/KLOC)')
plt.ylabel('Defectos por KLOC')
for i, v in enumerate(densidad):
    plt.text(i, v + 0.05, f'{v:.1f}', ha='center')
plt.tight_layout()
plt.show()