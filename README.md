# 🧮 Métodos Numéricos con Python + Streamlit

Aplicación web para **integración numérica** e **integración de EDO de primer orden** desarrollada en **Python** usando **Streamlit**.  

Permite:

- Calcular integrales definidas con:
  - **Regla del Trapecio compuesta**
  - **Simpson 1/3 compuesta**
  - **Simpson 3/8 compuesta**
- Resolver **ecuaciones diferenciales ordinarias de 1er orden**:
  - **Euler**
  - **Euler mejorado (Heun)**
  - **Runge–Kutta de 4to orden (RK4)**
- Exportar resultados de integración a **Excel** con los puntos y fórmulas usadas.

---

## 📁 Estructura del proyecto

Los archivos principales son:

- `ProyectoFinal.py` → archivo principal de la app (se puede renombrar a `app.py` si se desea).
- `requirements.txt` → dependencias necesarias para ejecutar la app localmente o en Streamlit Cloud.

---

## ⚙️ Tecnologías utilizadas

- [Python 3.x](https://www.python.org/)
- [Streamlit](https://streamlit.io/) – interfaz web
- [NumPy](https://numpy.org/) – operaciones numéricas
- [SymPy](https://www.sympy.org/) – manejo simbólico de funciones
- [Pandas](https://pandas.pydata.org/) – tablas de datos
- [XlsxWriter](https://xlsxwriter.readthedocs.io/) – generación de archivos Excel

---

## 🧩 Cómo se usa la aplicación

La app tiene **dos pestañas** principales:

1. **Integración numérica**
2. **EDO 1er orden**

### 1️⃣ Pestaña: Integración numérica

Permite calcular una integral definida con tres métodos:
- Trapecio compuesto  
- Simpson 1/3 compuesto  
- Simpson 3/8 compuesto  

Hay **dos modos de entrada**:

#### a) Intervalo uniforme
- Ingresas:
  - `f(x)` (como texto, ver sintaxis abajo 👇)
  - límites `a` y `b`
  - número de subintervalos `n`
- La app:
  - genera los puntos equiespaciados `x_i`
  - evalúa `f(x_i)`
  - aplica el método seleccionado
  - muestra tabla con `i`, `x_i`, `f(x_i)` y el valor aproximado de la integral
  - permite descargar un **Excel** con:
    - puntos `x_i` y `f(x_i)`
    - valor de la integral
    - resumen de la fórmula usada

#### b) Puntos manuales
- Ingresas tú mismo una tabla con:
  - columna `x_i`
  - columna `f(x_i)`
- La app usa esos puntos para:
  - aplicar Trapecio / Simpson 1/3 / Simpson 3/8
  - mostrar el valor aproximado de la integral
  - descargar un **Excel** con los puntos y la fórmula usada.

⚠️ Para Simpson 1/3: `n` (el número de subintervalos) debe ser **par**.  
⚠️ Para Simpson 3/8: `n` debe ser **múltiplo de 3**.

---

### 2️⃣ Pestaña: EDO 1er orden

Resuelve ecuaciones del tipo:

\[
y' = f(x, y)
\]

Ingresas:

- `f(x, y)` en un campo de texto (ver sintaxis abajo)
- condición inicial `x0`, `y0`
- valor final `x_final`
- paso `h`
- método: `Euler`, `Euler mejorado` o `Runge–Kutta 4`

La app:

- Construye los valores `x_k` desde `x0` hasta `x_final` con incremento `h`.
- Calcula `y_k` iterando el método elegido.
- Muestra una tabla con:
  - `k`, `x_k`, `y_k`
- Para el caso especial:

  ```text
  f(x,y) = y - x**2 + 1
  x0 = 0
  y0 = 0.5

también muestra:

* solución exacta

* error absoluto |y\_num - y\_exacta|

* gráfica comparando numérico vs exacto.

🧾 Sintaxis para ingresar fórmulas

La app utiliza SymPy para interpretar las funciones.

Aquí se explica cómo escribir correctamente las expresiones en los campos de texto.

✅ Reglas generales

* La variable independiente en integración es x.

* La ecuación diferencial usa variables x y y.

* El operador de potencia es \*\* (doble asterisco).

* El símbolo ^ también se acepta (la app lo convierte internamente a \*\*).

* Para la función exponencial e^(...) se debe usar exp(...).

La app hace un preprocesado automático:

* "reemplaza ^ → \*\*"

* "reemplaza e^(...) → exp(...)"

Aun así, se recomienda escribir directamente con \*\* y exp.

🔢 Operadores básicos

* Suma: +

* Resta: -

* Multiplicación: \*

* División: /

* Potencia: x\*\*2, x\*\*3, etc.

Ejemplo:

x\*\*3 - 2\*x + 1

📐 Funciones soportadas (más comunes)

sin(x) → seno

cos(x) → coseno

tan(x) → tangente

exp(x) →

𝑒

𝑥

e

x

log(x) → logaritmo natural

ln

⁡

(

𝑥

)

ln(x)

log10(x) → logaritmo base 10

sqrt(x) → raíz cuadrada

𝑥

x

`	`​


abs(x) → valor absoluto

∣

𝑥

∣

∣x∣

pi → constante

𝜋

π

🧮 Ejemplos para f(x) (integración)

sin

⁡

(

𝑥

)

sin(x)

sin(x)


𝑒

𝑥

2

e

x

2

exp(x\*\*2)


(si escribes e^(x^2) la app lo convierte a exp(x\*\*2))

1

2

𝜋



𝑒

𝑥

2

2π

`	`​

e

x

2

1

`	`​


1/(sqrt(2\*pi)\*exp(x\*\*2))


𝑥

\+

3

𝑥

2

−

ln

⁡

(

𝑥

)

x

`	`​

+3x

2

−ln(x)

sqrt(x) + 3\*x\*\*2 - log(x)

🧮 Ejemplos para f(x, y) (EDO)

Recuerda: estás describiendo y' = f(x, y).

𝑦

′

\=

𝑦

−

𝑥

2

\+

1

y

′

=y−x

2

+1

y - x\*\*2 + 1


𝑦

′

\=

𝑥

\+

𝑦

y

′

=x+y

x + y


𝑦

′

\=

𝑥

2

⋅

𝑒

𝑦

y

′

=x

2

⋅e

y

x\*\*2 \* exp(y)


𝑦

′

\=

−

2

𝑦

\+

sin

⁡

(

𝑥

)

y

′

=−2y+sin(x)

- 2\*y + sin(x)

▶️ Cómo ejecutar el proyecto localmente

1️⃣ Clonar el repositorio

git clone https://github.com/tu-usuario/tu-repo.git

cd tu-repo


(sustituye la URL por la de tu repositorio)

2️⃣ Crear y activar un entorno virtual (recomendado)

Windows:

python -m venv venv

venv\Scripts\activate


macOS / Linux:

python3 -m venv venv

source venv/bin/activate

3️⃣ Instalar las dependencias

Asegúrate de tener requirements.txt en la carpeta raíz del proyecto.

pip install -r requirements.txt


Contenido típico de requirements.txt:

* streamlit
* numpy
* sympy
* pandas
* xlsxwriter


(Puedes fijar versiones si lo deseas, por ejemplo streamlit==1.40.0, etc.)

4️⃣ Ejecutar la app

Si tu archivo principal se llama ProyectoFinal.py:

streamlit run ProyectoFinal.py


Si lo renombraste a app.py:

streamlit run app.py


Verás algo como:

Local URL:   http://localhost:8501

Network URL: http://192.168.x.x:8501


Abre el Local URL en tu navegador.
