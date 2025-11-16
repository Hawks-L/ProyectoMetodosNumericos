import streamlit as st
import sympy as sp
import numpy as np
import pandas as pd
from io import BytesIO
import re

st.set_page_config(page_title="Métodos Numéricos", page_icon="🧮", layout="wide")

st.title("🧮 Métodos Numéricos")
st.write("Integración numérica y resolución de EDO de primer orden con Python + Streamlit.")

# ---------------------------------------------------------------------
# Helpers numéricos
# ---------------------------------------------------------------------
def integrar_trapecio(x_vals, f_vals):
    h = x_vals[1] - x_vals[0]
    I = h * (0.5 * f_vals[0] + f_vals[1:-1].sum() + 0.5 * f_vals[-1])
    return I, h

def integrar_simpson_1_3(x_vals, f_vals):
    n = len(x_vals) - 1
    h = x_vals[1] - x_vals[0]
    if n % 2 != 0:
        return None, h
    I = f_vals[0] + f_vals[-1]
    I_4 = f_vals[1:-1:2].sum()
    I_2 = f_vals[2:-1:2].sum()
    I = (h / 3) * (I + 4 * I_4 + 2 * I_2)
    return I, h

def integrar_simpson_3_8(x_vals, f_vals):
    n = len(x_vals) - 1
    h = x_vals[1] - x_vals[0]
    if n % 3 != 0:
        return None, h
    I = f_vals[0] + f_vals[-1]
    idx_3 = [i for i in range(1, n) if i % 3 != 0]
    idx_2 = [i for i in range(3, n, 3)]
    I_3 = f_vals[idx_3].sum() if idx_3 else 0
    I_2 = f_vals[idx_2].sum() if idx_2 else 0
    I = (3 * h / 8) * (I + 3 * I_3 + 2 * I_2)
    return I, h

# ---------------------------------------------------------------------
# Conversión de f(x) de Python → fórmula Excel
# ---------------------------------------------------------------------
EXCEL_FUNCS = {
    r'\bexp\(': 'EXP(',
    r'\bsin\(': 'SIN(',
    r'\bcos\(': 'COS(',
    r'\btan\(': 'TAN(',
    r'\basin\(': 'ASIN(',
    r'\bacos\(': 'ACOS(',
    r'\batan\(': 'ATAN(',
    r'\blog10\(': 'LOG10(',
    r'\blog\(': 'LN(',       # log natural
    r'\bsqrt\(': 'SQRT(',
    r'\babs\(': 'ABS(',
}

def python_to_excel_formula(f_str: str, cell_ref: str) -> str:
    """Convierte una expresión tipo Python/SymPy a una fórmula Excel,
    sustituyendo la variable x por 'cell_ref' (p.ej. 'B5')."""
    s = f_str.strip()
    # normalizar ^/** y e^(...) → EXP(...)
    s = s.replace('^', '**')
    s = s.replace('e**(', 'exp(').replace('e^(', 'exp(')

    # reemplazar funciones conocidas por sus equivalentes Excel
    for pat, repl in EXCEL_FUNCS.items():
        s = re.sub(pat, repl, s)

    # potencia ** → ^
    s = s.replace('**', '^')

    # constantes y variable
    s = re.sub(r'\bpi\b', 'PI()', s)   # π
    # x como variable solitaria → B5, etc.
    s = re.sub(r'\bx\b', cell_ref, s)

    # algunos espacios innecesarios
    s = s.replace(' ', '')
    # al final devolver con '='
    return f'={s}'

# ---------------------------------------------------------------------
# Excel estilo guía con FÓRMULAS en posiciones exactas
# ---------------------------------------------------------------------
def excel_integracion_estilo_guia_con_formulas(f_str_for_excel: str, a, b, n):
    """
    Crea hoja 'Integración' con:
      B1:'a' C1:a   D1:'b' E1:b   F1:'n' G1:n
      B2:'h' C2: =(E1-C1)/G1
      cabecera fila 3: B3:'x' C3:'f(x)'
      desde fila 5: A5:'x_0' B5:=$C$1 C5:=f(B5) ... y así
      G5: 'Integral'       con fórmula trapezoidal
      G6: 'Integral S1/3'  con fórmula Simpson 1/3
      G7: 'Integral S3/8'  con fórmula Simpson 3/8
    """
    output = BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        wb = writer.book
        ws = wb.add_worksheet("Integración")
        bold = wb.add_format({"bold": True})

        # cabecera a, b, n
        ws.write(0, 1, "a", bold); ws.write(0, 2, a)
        ws.write(0, 3, "b", bold); ws.write(0, 4, b)
        ws.write(0, 5, "n", bold); ws.write(0, 6, int(n))

        # h
        ws.write(1, 1, "h", bold)
        ws.write_formula(1, 2, "=(E1-C1)/G1")  # C2

        # encabezados x / f(x)
        ws.write(2, 1, "x", bold)
        ws.write(2, 2, "f(x)", bold)

        start_row = 4  # fila 5 (index 4)
        last_row = start_row + int(n)  # inclusive

        # x_0
        ws.write(start_row, 0, "x_0")
        ws.write_formula(start_row, 1, "=$C$1")  # B5 = a
        # f(x_0)
        ws.write_formula(start_row, 2, python_to_excel_formula(f_str_for_excel, "B5"))

        # x_i y f(x_i)
        for i in range(1, int(n) + 1):
            r = start_row + i
            ws.write(r, 0, f"x_{i}")
            # B_(r) = B_(r-1) + $C$2
            ws.write_formula(r, 1, f"=B{r}+$C$2")  # ojo: r es 0-index, Excel es 1-index
            # corregir índice de fila Excel:
            # En realidad arriba usamos r (0-index). Necesitamos el número real de fila Excel:
            # número Excel = r+1. Para referir B_{r} (excel) en fórmula hay que usar r (excel-1)+1 = r.
            # Para simplificar, reescribimos con números correctos:
        # corrección: volvemos a escribir el bucle correctamente con índices Excel
    output.seek(0)
    return output

# ---- Helpers para EDO → fórmulas de Excel ----
def python_to_excel_formula_edo(f_str: str, x_cell: str, y_cell: str) -> str:
    """
    Convierte f(x,y) escrita estilo Python/SymPy a una fórmula Excel,
    reemplazando x -> x_cell y y -> y_cell.
    """
    s = f_str.strip()
    # normalizar ^/** y e^(...) → exp(...)
    s = s.replace('^', '**')
    s = s.replace('e**(', 'exp(').replace('e^(', 'exp(')

    # funciones conocidas
    for pat, repl in EXCEL_FUNCS.items():
        s = re.sub(pat, repl, s)

    # potencia
    s = s.replace('**', '^')

    # constantes
    s = re.sub(r'\bpi\b', 'PI()', s)

    # variable x, y
    s = re.sub(r'\bx\b', x_cell, s)
    s = re.sub(r'\by\b', y_cell, s)

    s = s.replace(' ', '')
    return f'={s}'


def excel_edo_euler_con_formulas(f_str_for_excel: str, x0, y0, h, n_steps):
    """
    Crea una hoja 'EDO_Euler' con las fórmulas del método de Euler:
      fila 1: x0, y0, h, n
      fila 3: encabezados k, x_k, y_k, f(x_k,y_k)
      fila 4..: iteraciones con fórmulas.
    """
    output = BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        wb = writer.book
        ws = wb.add_worksheet("EDO_Euler")
        bold = wb.add_format({"bold": True})

        # fila 1: parámetros
        ws.write(0, 1, "x0", bold); ws.write(0, 2, x0)
        ws.write(0, 3, "y0", bold); ws.write(0, 4, y0)
        ws.write(0, 5, "h", bold);  ws.write(0, 6, h)
        ws.write(0, 7, "n", bold);  ws.write(0, 8, int(n_steps))

        # fila 3: encabezados
        ws.write(2, 0, "k", bold)
        ws.write(2, 1, "x_k", bold)
        ws.write(2, 2, "y_k", bold)
        ws.write(2, 3, "f(x_k,y_k)", bold)

        start_row = 4   # fila Excel 5 para k=0

        # k = 0
        ws.write(start_row - 1, 0, 0)          # A5 = 0
        ws.write_formula(start_row - 1, 1, "=$C$1")  # B5 = x0
        ws.write_formula(start_row - 1, 2, "=$E$1")  # C5 = y0
        ws.write_formula(
            start_row - 1, 3,
            python_to_excel_formula_edo(f_str_for_excel, "B5", "C5")
        )

        # k = 1..n_steps
        for k in range(1, int(n_steps) + 1):
            r = start_row - 1 + k      # índice de fila 0-based
            excel_row = r + 1          # número de fila en Excel

            ws.write(r, 0, k)          # A = k
            # x_k = x_{k-1} + h
            ws.write_formula(r, 1, f"=B{excel_row-1}+$G$1")
            # y_k = y_{k-1} + h*f(x_{k-1},y_{k-1})
            ws.write_formula(r, 2, f"=C{excel_row-1}+$G$1*D{excel_row-1}")
            # f(x_k,y_k)
            ws.write_formula(
                r, 3,
                python_to_excel_formula_edo(f_str_for_excel, f"B{excel_row}", f"C{excel_row}")
            )

        ws.set_column("A:D", 16)

    output.seek(0)
    return output


# --------- Reescribimos excel_integracion_estilo_guia_con_formulas con índices correctos ----------
def excel_integracion_estilo_guia_con_formulas(f_str_for_excel: str, a, b, n):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        wb = writer.book
        ws = wb.add_worksheet("Integración")
        bold = wb.add_format({"bold": True})

        # B1..G1
        ws.write(1-1, 2-1, "a", bold); ws.write(1-1, 3-1, a)          # B1,C1
        ws.write(1-1, 4-1, "b", bold); ws.write(1-1, 5-1, b)          # D1,E1
        ws.write(1-1, 6-1, "n", bold); ws.write(1-1, 7-1, int(n))     # F1,G1

        # B2..C2
        ws.write(2-1, 2-1, "h", bold)
        ws.write_formula(2-1, 3-1, "=(E1-C1)/G1")  # C2

        # B3..C3 headers
        ws.write(3-1, 2-1, "x", bold)
        ws.write(3-1, 3-1, "f(x)", bold)

        start_row = 5  # Excel: fila 5 para el primer dato
        # x_0
        ws.write(start_row-1, 1-1, "x_0")           # A5
        ws.write_formula(start_row-1, 2-1, "=$C$1") # B5 = a
        ws.write_formula(start_row-1, 3-1, python_to_excel_formula(f_str_for_excel, f"B{start_row}"))  # C5

        # x_i y f(x_i)
        for i in range(1, int(n) + 1):
            r = start_row + i  # fila Excel
            ws.write(r-1, 1-1, f"x_{i}")                                   # A_r
            ws.write_formula(r-1, 2-1, f"=B{r-1}+$C$2")                     # B_r = B_{r-1} + $C$2
            ws.write_formula(r-1, 3-1, python_to_excel_formula(f_str_for_excel, f"B{r}"))  # C_r

        first_fx_row = start_row
        last_fx_row  = start_row + int(n)

        # ---- Resultados a la derecha (F/G columnas)
        ws.write(first_fx_row-1, 6-1, "Integral", bold)            # F5
        ws.write(first_fx_row,   6-1, "Integral S1/3", bold)       # F6
        ws.write(first_fx_row+1, 6-1, "Integral S3/8", bold)       # F7

        # Trapecio: =(C2/2)*(C5 + C{last} + 2*SUM(C6:C{last-1}))
        if last_fx_row - first_fx_row >= 1:
            trap_sum_inner = f"C{first_fx_row+1}:C{last_fx_row-1}"
            trap_formula = f"=(C$2/2)*(C{first_fx_row}+C{last_fx_row}+2*SUM({trap_sum_inner}))"
        else:
            trap_formula = f"=(C$2/2)*(C{first_fx_row}+C{last_fx_row})"
        ws.write_formula(first_fx_row-1, 7-1, trap_formula)        # G5

        # Simpson 1/3: =(C2/3)*(C5 + C{last} + 4*(C impares) + 2*(C pares internas))
        # impares: i=1,3,5,... → filas: first+1, first+3, ...
        # pares internas: i=2,4,...,n-2 → filas: first+2, first+4, ...
        n_sub = int(n)
        if n_sub % 2 == 0 and n_sub >= 2:
            odd_rows  = [r for r in range(first_fx_row+1, last_fx_row, 2)]
            even_rows = [r for r in range(first_fx_row+2, last_fx_row, 2)]
            odd_sum = "+".join([f"C{r}" for r in odd_rows]) if odd_rows else "0"
            even_sum = "+".join([f"C{r}" for r in even_rows]) if even_rows else "0"
            s13_formula = f"=(C$2/3)*(C{first_fx_row}+C{last_fx_row}+4*({odd_sum})+2*({even_sum}))"
        else:
            s13_formula = "=NA()"
        ws.write_formula(first_fx_row, 7-1, s13_formula)           # G6

        # Simpson 3/8: =(3*C2/8)*(C5 + C{last} + 3*(no múltiplos de 3 internos) + 2*(múltiplos de 3 internos))
        if n_sub % 3 == 0 and n_sub >= 3:
            # internos i=1..n-1
            idx_not_3 = [i for i in range(1, n_sub) if i % 3 != 0]
            idx_is_3  = [i for i in range(1, n_sub) if i % 3 == 0]
            rows_not3 = [first_fx_row + i for i in idx_not_3]
            rows_is3  = [first_fx_row + i for i in idx_is_3]
            sum_not3 = "+".join([f"C{r}" for r in rows_not3]) if rows_not3 else "0"
            sum_is3  = "+".join([f"C{r}" for r in rows_is3]) if rows_is3 else "0"
            s38_formula = f"=(3*C$2/8)*(C{first_fx_row}+C{last_fx_row}+3*({sum_not3})+2*({sum_is3}))"
        else:
            s38_formula = '"Método inválido (n no múltiplo de 3)"'
        ws.write_formula(first_fx_row+1, 7-1, s38_formula)         # G7

        # Formato de ancho de columnas
        ws.set_column("A:A", 10)
        ws.set_column("B:C", 14)
        ws.set_column("F:G", 18)

    output.seek(0)
    return output

# ---------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------
tab_int, tab_edo = st.tabs(["🟣 Integración numérica", "📘 EDO 1er orden"])

# ---------------------------------------------------------------------
# INTEGRACIÓN
# ---------------------------------------------------------------------
with tab_int:
    st.subheader("🟣 Integración numérica")
    st.write("Métodos: **Trapecio compuesto**, **Simpson 1/3 compuesto** y **Simpson 3/8 compuesto**.")

    col1, col2 = st.columns(2)
    with col1:
        modo = st.radio("Modo de entrada", ["Intervalo uniforme", "Puntos manuales"])
    with col2:
        metodo = st.selectbox(
            "Método (para el cálculo mostrado en pantalla)",
            ["Trapecio compuesto", "Simpson 1/3 compuesto", "Simpson 3/8 compuesto"]
        )

    # ============== MODO INTERVALO ==============
    if modo == "Intervalo uniforme":
        f_str = st.text_input("f(x) =", "exp(x**2)")
        a = st.number_input("Límite inferior a", value=0.0, step=0.1)
        b = st.number_input("Límite superior b", value=1.0, step=0.1)
        n = st.number_input("Número de subintervalos n", value=10, min_value=2, step=1)

        if st.button("Calcular integración", type="primary"):
            x = sp.Symbol("x")

            # limpiar entrada Python -> función para cálculo
            f_str_clean = f_str.replace("^", "**")
            f_str_clean = f_str_clean.replace("e^(", "exp(").replace("e**(", "exp(")
            try:
                f = sp.lambdify(x, f_str_clean, "numpy")
            except Exception as e:
                st.error(f"No se pudo interpretar la función: {e}")
                st.stop()

            x_vals = np.linspace(a, b, int(n) + 1)
            f_vals = f(x_vals)

            if metodo == "Trapecio compuesto":
                I, h = integrar_trapecio(x_vals, f_vals)
            elif metodo == "Simpson 1/3 compuesto":
                I, h = integrar_simpson_1_3(x_vals, f_vals)
                if I is None:
                    st.warning("Simpson 1/3 requiere que n sea par.")
                    st.stop()
            else:
                I, h = integrar_simpson_3_8(x_vals, f_vals)
                if I is None:
                    st.warning("Simpson 3/8 requiere que n sea múltiplo de 3.")
                    st.stop()

            df = pd.DataFrame({"i": range(len(x_vals)), "x_i": x_vals, "f(x_i)": f_vals})
            st.success(f"Resultado aproximado ({metodo}): **{I}**")
            st.caption(f"Paso h = {h}")
            st.dataframe(df, use_container_width=True, height=320)

            # Excel con fórmulas EXACTAS en posiciones (como la guía)
            excel_buf = excel_integracion_estilo_guia_con_formulas(
                f_str_for_excel=f_str_clean,
                a=a, b=b, n=int(n)
            )

            st.download_button(
                "📥 Descargar Excel (con fórmulas)",
                data=excel_buf,
                file_name="Integracion_Numerica.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

    # ============== MODO PUNTOS ==============
    else:
        st.write("Introduce los puntos de integración manualmente (x equiespaciados si usarás Simpson).")
        df_default = pd.DataFrame({"x_i": [0.0, 0.1, 0.2, 0.3], "f(x_i)": [1.0, 1.01005, 1.02020, 1.03045]})
        df_points = st.data_editor(df_default, num_rows="dynamic", use_container_width=True)

        f_str = st.text_input("f(x) para exportar fórmula a Excel (opcional, ej: exp(x**2))", "exp(x**2)")

        if st.button("Calcular integración con puntos", type="primary"):
            if df_points.empty or len(df_points) < 2:
                st.error("Debes poner al menos 2 puntos.")
                st.stop()

            x_vals = df_points["x_i"].to_numpy(dtype=float)
            f_vals = df_points["f(x_i)"].to_numpy(dtype=float)

            diffs = np.diff(x_vals)
            if len(diffs) > 0:
                h = diffs[0]
            else:
                h = 0.0

            a = x_vals[0]
            b = x_vals[-1]
            n = len(x_vals) - 1

            # cálculo mostrado en pantalla con los puntos dados
            if metodo == "Trapecio compuesto":
                I, _ = integrar_trapecio(x_vals, f_vals)
            elif metodo == "Simpson 1/3 compuesto":
                I, _ = integrar_simpson_1_3(x_vals, f_vals)
                if I is None:
                    st.warning("Simpson 1/3 requiere número de subintervalos par.")
                    st.stop()
            else:
                I, _ = integrar_simpson_3_8(x_vals, f_vals)
                if I is None:
                    st.warning("Simpson 3/8 requiere número de subintervalos múltiplo de 3.")
                    st.stop()

            st.success(f"Resultado aproximado ({metodo}) con tus puntos: **{I}**")
            st.caption(f"h estimado = {h}")
            st.dataframe(df_points, use_container_width=True)

            # Excel: reconstruimos con fórmulas (x desde a y sumando h), y f(x) con la fórmula dada
            f_str_clean = f_str.replace("^", "**").replace("e^(", "exp(").replace("e**(", "exp(")
            excel_buf = excel_integracion_estilo_guia_con_formulas(
                f_str_for_excel=f_str_clean,
                a=a, b=b, n=int(n)
            )

            st.download_button(
                "📥 Descargar Excel (con fórmulas)",
                data=excel_buf,
                file_name="Integracion_Numerica_puntos.xlsx",
                mime="application/vnd.openxmlformats-officedocument-spreadsheetml.sheet"
            )

# ---------------------------------------------------------------------
# EDO
# ---------------------------------------------------------------------
with tab_edo:
    st.subheader("📘 Ecuaciones diferenciales de 1er orden")
    st.write("Resolveremos: **y' = f(x, y)** con Euler, Euler mejorado y Runge-Kutta 4.")

    f_str = st.text_input("f(x, y) =", "y - x**2 + 1", key="edo_f")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        x0 = st.number_input("x0", value=0.0, step=0.1)
    with col2:
        y0 = st.number_input("y0", value=0.5, step=0.1)
    with col3:
        xf = st.number_input("x final", value=2.0, step=0.1)
    with col4:
        h = st.number_input("Paso h", value=0.2, step=0.05)

    metodo_edo = st.selectbox("Método EDO", ["Euler", "Euler mejorado", "Runge-Kutta 4"])

    if st.button("Resolver EDO", type="primary", key="edo_btn"):
        x_sym, y_sym = sp.symbols("x y")
        f_str_clean = f_str.replace("^", "**").replace("e^(", "exp(").replace("e**(", "exp(")
        try:
            f = sp.lambdify((x_sym, y_sym), f_str_clean, "numpy")
        except Exception as e:
            st.error(f"No se pudo interpretar la función: {e}")
            st.stop()

        n_steps = int(np.ceil((xf - x0) / h))
        xs = [x0]
        ys = [y0]
        xk, yk = x0, y0

        for _ in range(n_steps):
            if metodo_edo == "Euler":
                yk1 = yk + h * f(xk, yk)
            elif metodo_edo == "Euler mejorado":
                y_pred = yk + h * f(xk, yk)
                yk1 = yk + (h / 2) * (f(xk, yk) + f(xk + h, y_pred))
            else:  # RK4
                k1 = f(xk, yk)
                k2 = f(xk + h / 2, yk + h * k1 / 2)
                k3 = f(xk + h / 2, yk + h * k2 / 2)
                k4 = f(xk + h, yk + h * k3)
                yk1 = yk + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4)

            xk = xk + h
            xs.append(xk)
            ys.append(yk1)
            yk = yk1

        df_edo = pd.DataFrame({
            "k": range(len(xs)),
            "x_k": xs,
            "y_k": ys
        })

        # --- Solución exacta (solo para y' = y - x**2 + 1) ---
        y_exact = None
        if f_str_clean.replace(" ", "") == "y-x**2+1" and x0 == 0 and y0 == 0.5:
            xs_np = np.array(xs)
            y_exact = (xs_np + 1)**2 - 0.5 * np.exp(xs_np)
            df_edo["y_exacta"] = y_exact
            df_edo["error_abs"] = np.abs(df_edo["y_k"] - df_edo["y_exacta"])

        st.dataframe(df_edo, use_container_width=True)

        # --- Gráfica numérico vs exacto ---
        with st.expander("Ver gráfica"):
            if y_exact is not None:
                plot_df = pd.DataFrame({
                    "x": xs,
                    metodo_edo: ys,
                    "Exacta": y_exact
                }).set_index("x")
            else:
                plot_df = pd.DataFrame({
                    "x": xs,
                    metodo_edo: ys
                }).set_index("x")

            st.line_chart(plot_df)
