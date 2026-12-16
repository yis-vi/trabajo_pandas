import pandas as pd
import matplotlib.pyplot as plt

datos_pelis =pd.read_csv("peliculas - peliculas.csv")

tabla=datos_pelis[["titulo", "genero","calificacion"]]
tabla["clasica"] =datos_pelis["anio"] <1995
lista= []
for nota in tabla["calificacion"]:
    if nota>8.5:
        lista.append("Excelente")
    elif nota>=7.0:
        lista.append("Buena")
    elif nota>=5.0:
        lista.append("Regular")
    elif nota>=3.0:
        lista.append("Mala")
    else:
        lista.append("Pésima")

tabla["apreciacion"] = lista
tabla.to_csv("peliculas_procesadas.csv", index=False)
promedios=tabla.groupby("genero")["calificacion"].mean()

plt.bar(promedios.index, promedios.values)
plt.title("Promedio de calificacion por genero")
plt.xlabel("Genero")
plt.ylabel("Promedio")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Generos_calificaciones.png")
plt.show()

cantidades=tabla.groupby("genero").size()

plt.bar(cantidades.index, cantidades.values)
plt.title("Cantidad de peliculas por genero")
plt.xlabel("Genero")
plt.ylabel("Cantidad")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Generos_cantidad.png")
plt.show()