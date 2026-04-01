#Enlace del Colab https://colab.research.google.com/drive/1zHJ93iaLeqjpmF_cTdM2yZNIaEsWMDlQ?usp=sharing
import matplotlib.pyplot as plt

componentes = ['UI', 'Lógica de negocio', 'Acceso a datos', 'Servicios externos']
cobertura = [55, 72, 88, 61]

plt.barh(componentes, cobertura, color='lightgreen')
plt.title('Cobertura de pruebas por componente (%)')
plt.xlabel('Cobertura (%)')
plt.xlim(0, 100)
for i, v in enumerate(cobertura):
    plt.text(v + 1, i, f'{v}%', va='center')
plt.tight_layout()
plt.show()