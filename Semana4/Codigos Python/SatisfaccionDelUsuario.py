#Enlace del Colab https://colab.research.google.com/drive/1zHJ93iaLeqjpmF_cTdM2yZNIaEsWMDlQ?usp=sharing
import matplotlib.pyplot as plt

sprints = ['Sprint 1', 'Sprint 2', 'Sprint 3', 'Sprint 4']
satisfaccion = [2.8, 3.3, 3.9, 4.3]

plt.plot(sprints, satisfaccion, 's--', color='steelblue', linewidth=2, markersize=8)
plt.title('Satisfacción del usuario (escala 1-5)')
plt.ylabel('Puntuación')
plt.ylim(1, 5)
for i, v in enumerate(satisfaccion):
    plt.text(i, v + 0.1, str(v), ha='center')
plt.tight_layout()
plt.show()