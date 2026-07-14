# Generador de Números Pseudoaleatorios y Pruebas Estadísticas

Este repositorio contiene una implementación en Python de un **Generador Congruencial Lineal (LCG)** y un conjunto de **pruebas estadísticas** esenciales para evaluar la calidad, uniformidad e independencia de los números pseudoaleatorios generados.

Este tipo de algoritmos y pruebas son fundamentales en áreas como la simulación de sistemas, métodos de Montecarlo y criptografía básica.

## 🚀 Características

El script incluye las siguientes funcionalidades:

1. **Generador Congruencial Lineal:** Implementación clásica matemática para generar secuencias numéricas pseudoaleatorios normalizadas en el intervalo `[0, 1)`.
2. **Prueba de Promedios:** Evalúa si la media de los números generados es estadísticamente igual a `0.5` usando la distribución normal estándar ($Z$).
3. **Prueba de Frecuencias ($\chi^2$):** Comprueba la uniformidad dividiendo el rango `[0, 1)` en 10 intervalos iguales y calculando el estadístico Chi-cuadrada.
4. **Prueba de Póker:** Analiza la independencia analizando la frecuencia de combinaciones de dígitos en los decimales (pares, tercias, full, póker, etc.).
5. **Prueba de Corridas arriba y abajo:** Verifica la aleatoriedad e independencia analizando las rachas o secuencias crecientes y decrecientes de los datos.

## 📊 Estructura del Código

El archivo principal cuenta con las siguientes funciones:

* `metodoCongruencial(semilla, a, c, m, cantidad)`: Generador principal de números basado en la fórmula: 
  $$X_{i+1} = (a \cdot X_i + c) \pmod{m}$$
* `pruebaPromedios(numeros)`: Aplica la prueba de medias.
* `pruebaFrecuencias(numeros)`: Determina la distribución uniforme mediante Chi-cuadrada.
* `clasificar(numero)`: Clasifica un número decimal en base al juego de Póker de 5 dígitos.
* `pruebaPoker(numeros)`: Cuenta las frecuencias de las categorías de póker observadas.
* `pruebaCorridas(numeros)`: Realiza el test de corridas (rachas ascendentes y descendentes).

## 🛠️ Requisitos e Instalación

Este proyecto no requiere de bibliotecas de terceros, ya que está construido utilizando únicamente la biblioteca estándar de Python.

1. Clona este repositorio:
   ```bash
   git clone https://github.com/tu-usuario/nombre-del-repositorio.git
   cd nombre-del-repositorio
   ```

2. Asegúrate de tener instalado Python 3.x. Puedes verificarlo con:
   ```bash
   python --version
   ```

## 💻 Uso

Para ejecutar el generador junto con las pruebas estadísticas preconfiguradas, simplemente ejecuta el archivo script:

```bash
python main.py
```

### Configuración por defecto en el código:
El bloque principal (`__main__`) viene configurado por defecto con los siguientes parámetros de prueba:
* **Semilla ($X_0$):** `9825`
* **Multiplicador ($a$):** `45`
* **Constante aditiva ($c$):** `23`
* **Módulo ($m$):** `512`
* **Cantidad de números:** `20`

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Siéntete libre de usarlo, modificarlo y adaptarlo a tus necesidades académicas o profesionales.
