# Figuras del libro

Las 28 figuras tienen una versión PDF vectorial utilizada por LaTeX y una vista previa PNG para consultar en GitHub. Los datos de las ilustraciones son didácticos. Las figuras no representan resultados empíricos de las investigaciones citadas.

Para regenerarlas desde la raíz del proyecto se ejecutan los tres scripts siguientes. Se requieren Python, NumPy, SciPy y Matplotlib.

```powershell
python Ilustraciones/generar_ilustraciones.py
python editorial/generar_forma_histogramas.py
python editorial/generar_chebyshev.py
```

El primer script produce las 23 figuras iniciales. Los otros dos producen los histogramas y las comparaciones de asimetría, curtosis y Chebyshev añadidos después.
