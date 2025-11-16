# 🧮 Métodos Numéricos con Python + Streamlit

Aplicación web para **integración numérica** e **integración de EDO de
primer orden** desarrollada en **Python** usando **Streamlit**.

Permite:

-   Calcular integrales definidas con:
    -   **Regla del Trapecio compuesta**
    -   **Simpson 1/3 compuesta**
    -   **Simpson 3/8 compuesta**
-   Resolver **ecuaciones diferenciales ordinarias de 1er orden**:
    -   **Euler**
    -   **Euler mejorado (Heun)**
    -   **Runge--Kutta de 4to orden (RK4)**
-   Exportar resultados de integración a **Excel** con los puntos y
    fórmulas usadas.

------------------------------------------------------------------------

## 📁 Estructura del proyecto

Los archivos principales son:

-   `ProyectoFinal.py` → archivo principal de la app (puedes renombrarlo
    a `app.py` si lo deseas).
-   `requirements.txt` → dependencias necesarias para ejecutar la app
    localmente o en Streamlit Cloud.

------------------------------------------------------------------------

## ⚙️ Tecnologías utilizadas

-   Python 3.x
-   Streamlit
-   NumPy
-   SymPy
-   Pandas
-   XlsxWriter

------------------------------------------------------------------------

## 🧩 Cómo se usa la aplicación

La app tiene **dos pestañas** principales:

1.  **Integración numérica**
2.  **EDO 1er orden**

------------------------------------------------------------------------

## 1️⃣ Pestaña: Integración numérica

Permite calcular una integral definida con:

-   Trapecio compuesto\
-   Simpson 1/3 compuesto\
-   Simpson 3/8 compuesto

### Modos de uso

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

------------------------------------------------------------------------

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

------------------------------------------------------------------------

## 🧾 Sintaxis para funciones

-   Potencia: `**`
-   Acepta `^`
-   Exponenciales: `exp(x)`
-   Funciones comunes: `sin`, `cos`, `tan`, `log`, `log10`, `sqrt`,
    `abs`, `pi`
    
------------------------------------------------------------------------

## ▶️ Ejecución local

``` bash
git clone https://github.com/tu-usuario/tu-repo.git
cd tu-repo
```

Crear entorno virtual y activar:

``` bash
python -m venv venv
venv/Scripts/activate   # Windows
source venv/bin/activate  # Linux/Mac
```

Instalar dependencias:

``` bash
pip install -r requirements.txt
```

Ejecutar:

``` bash
streamlit run ProyectoFinal.py
```

------------------------------------------------------------------------

## ☁️ Streamlit Cloud

URL:

    https://proyectometodosnumericos-9hwkhnlgrcazshe3beplke.streamlit.app


------------------------------------------------------------------------


# 🧮 Numerical Methods with Python + Streamlit

Web application for **numerical integration** and **first-order ODEs integration** developed in **Python** using **Streamlit**.

It allows you to:

-   Calculate definite integrals with:
    -   **Compound trapezoidal rule**
    -   **Compound Simpson 1/3**
    -   **Compound Simpson 3/8**
- Solve **first-order ordinary differential equations**:
    - **Euler**
    - **Improved Euler (Heun)**
    - **Fourth-order Runge-Kutta (RK4)**
- Export integration results to **Excel** with the points and
  formulas used.

------------------------------------------------------------------------

## 📁 Project structure

The main files are:

-   `FinalProject.py` → main app file (you can rename it
    to `app.py` if you wish).
-   `requirements.txt` → dependencies needed to run the app
    locally or on Streamlit Cloud.

------------------------------------------------------------------------

## ⚙️ Technologies used

-   Python 3.x
-   Streamlit
-   NumPy
-   SymPy
-   Pandas
-   XlsxWriter

------------------------------------------------------------------------

## 🧩 How to use the application

The app has **two main tabs**:

1.  **Numerical integration**
2.  **1st order ODE**

------------------------------------------------------------------------

## 1️⃣ Tab: Numerical integration

Allows you to calculate a definite integral with:

-   Compound trapezoid\
-   Compound Simpson 1/3\
-   Compound Simpson 3/8

### How to use

#### a) Uniform interval

- Enter:
  - `f(x)` (as text, see syntax below 👇)
  - limits `a` and `b`
  - number of subintervals `n`
- The app:
  - generates equispaced points `x_i`
  - evaluates `f(x_i)`
  - applies the selected method
  - displays a table with `i`, `x_i`, `f(x_i)`, and the approximate value of the integral
  - allows you to download an **Excel** file with:
    - points `x_i` and `f(x_i)`
    - value of the integral
    - summary of the formula used

#### b) Manual points
- You enter a table yourself with:
  - column `x_i`
  - column `f(x_i)`
- The app uses these points to:
  - apply Trapezoidal / Simpson 1/3 / Simpson 3/8
  - display the approximate value of the integral
  - download an **Excel** file with the points and the formula used.

⚠️ For Simpson 1/3: `n` (the number of subintervals) must be **even**.  
⚠️ For Simpson 3/8: `n` must be **a multiple of 3**.

------------------------------------------------------------------------

### 2️⃣ Tab: 1st order ODE

Solves equations of the type:

\[
y' = f(x, y)
\]

You enter:

- `f(x, y)` in a text field (see syntax below)
- initial condition `x0`, `y0`
- final value `x_final`
- step `h`
- method: `Euler`, `improved Euler`, or `Runge–Kutta 4`

The app:

- Constructs the values `x_k` from `x0` to `x_final` with increment `h`.
- Calculates `y_k` by iterating the chosen method.
- Displays a table with:
  - `k`, `x_k`, `y_k`
- For the special case:

```text
  f(x,y) = y - x**2 + 1
  x0 = 0
  y0 = 0.5
```

also displays:

* exact solution

* absolute error |y\_num - y\_exact|

* graph comparing numerical vs. exact.

------------------------------------------------------------------------

## 🧾 Syntax for functions

-   Power: `**`
-   Accepts `^`
-   Exponentials: `exp(x)`
-   Common functions: `sin`, `cos`, `tan`, `log`, `log10`, `sqrt`,
    `abs`, `pi`
    
------------------------------------------------------------------------

## ▶️ Local execution

``` bash
git clone https://github.com/tu-usuario/tu-repo.git
cd your-repo
```

Create virtual environment and activate:

``` bash
python -m venv venv
venv/Scripts/activate   # Windows
source venv/bin/activate  # Linux/Mac
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

Run:

``` bash
streamlit run FinalProject.py
```

------------------------------------------------------------------------

## ☁️ Streamlit Cloud

URL:

    https://proyectometodosnumericos-9hwkhnlgrcazshe3beplke.streamlit.app
