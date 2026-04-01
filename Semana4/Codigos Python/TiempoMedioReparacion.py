#Enlace del Colab https://colab.research.google.com/drive/1zHJ93iaLeqjpmF_cTdM2yZNIaEsWMDlQ?usp=sharing
import matplotlib.pyplot as plt

meses = ['Ene', 'Feb', 'Mar', 'Abr']
mttr = [9.5, 7.8, 6.2, 4.9]

plt.plot(meses, mttr, 'o-', color='orange', linewidth=2, markersize=8)
plt.title('Tiempo medio de reparación (MTTR) - Evolución mensual')
plt.ylabel('MTTR (horas)')
for i, v in enumerate(mttr):
    plt.text(i, v + 0.2, str(v), ha='center')
plt.tight_layout()
plt.show()