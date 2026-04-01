#Enlace del Colab https://colab.research.google.com/drive/1zHJ93iaLeqjpmF_cTdM2yZNIaEsWMDlQ?usp=sharing
import matplotlib.pyplot as plt

sprints = ['Sprint 1', 'Sprint 2', 'Sprint 3', 'Sprint 4']
defectos = [42, 31, 22, 14]

plt.bar(sprints, defectos, color='skyblue')
plt.title('Defectos detectados por sprint')
plt.ylabel('Número de defectos')
for i, v in enumerate(defectos):
    plt.text(i, v + 0.5, str(v), ha='center')
plt.tight_layout()
plt.show()