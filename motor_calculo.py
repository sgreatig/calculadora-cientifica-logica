import math
import cmath
import re
from itertools import product

# ================= 1. CIENTÍFICA, TRIGONOMETRÍA INVERSA Y POLARES =================
def _raiz_n(indice: float, valor: float) -> float:
    """Calcula la raíz n-ésima real (soporta índices impares de números negativos)."""
    if indice == 0:
        raise ValueError("El índice de la raíz no puede ser cero")
    if valor < 0:
        if int(indice) == indice and int(indice) % 2 == 1:
            return -((-valor) ** (1.0 / indice))
        raise ValueError("Raíz par de número negativo")
    return valor ** (1.0 / indice)

def _preprocesar_cientifica(expresion: str) -> str:
    expr = expresion.strip()
    expr = expr.replace("^", "**").replace("µ", "u")
    expr = expr.replace("×", "*").replace("÷", "/")
    expr = re.sub(r'(\d+(?:\.\d+)?|\))%(?!\s*(?:\d|\.|\(|[A-Za-z_]))', r'(\1/100)', expr)
    expr = expr.replace("π", "pi")
    expr = expr.replace("sin⁻¹", "asin").replace("cos⁻¹", "acos").replace("tan⁻¹", "atan")
    expr = expr.replace("R→P(", "rect_a_polar(").replace("P→R(", "polar_a_rect(")

    # Raíz cúbica: ∛(x) o ∛27 -> cbrt(...)
    expr = re.sub(r'∛\s*\(', 'cbrt(', expr)
    expr = re.sub(r'∛\s*(-?\d+(?:\.\d+)?)', r'cbrt(\1)', expr)

    # Raíz n-ésima (ˣ√): ej. 4ˣ√16 o 3ˣ√(27) -> nthroot(4, 16)
    expr = re.sub(r'(\([^()]+\)|\d+(?:\.\d+)?)\s*ˣ√\s*(\([^()]+\)|-?\d+(?:\.\d+)?)', r'nthroot(\1, \2)', expr)

    # Raíz cuadrada: √(x) o √9 -> sqrt(...)
    expr = re.sub(r'√\s*\(', 'sqrt(', expr)
    expr = re.sub(r'√\s*(\d+(?:\.\d+)?)', r'sqrt(\1)', expr)

    # Factorial con signo !
    expr = re.sub(r'(\d+)!', r'fact(\1)', expr)
    expr = re.sub(r'(\([^()]+\))!', r'fact\1', expr)

    prefijos = {
        "p": "1e-12", "n": "1e-9", "u": "1e-6", "m": "1e-3",
        "k": "1e3", "M": "1e6", "G": "1e9", "T": "1e12",
    }
    def reemplazar_prefijo(match):
        numero, prefijo = match.group(1), match.group(2)
        return f"({numero}*{prefijos[prefijo]})"

    expr = re.sub(r'(?<![A-Za-z_])(\d+(?:\.\d+)?)([pnumkMGT])(?![A-Za-z0-9_])', reemplazar_prefijo, expr)
    expr = re.sub(r'(\d)(\()', r'\1*\2', expr)
    expr = re.sub(r'(\))(\d|\()', r'\1*\2', expr)
    expr = re.sub(r'(\d)(pi|e|sin|cos|tan|asin|acos|atan|sqrt|cbrt|nthroot|log|ln|fact)', r'\1*\2', expr)
    return expr

def evaluar_cientifica(expresion: str, modo_radianes: bool = False) -> str:
    """Evalúa expresiones científicas respetando el modo DEG (grados) o RAD (radianes)."""
    if not expresion or not expresion.strip():
        return "0"

    if modo_radianes:
        fn_sin, fn_cos, fn_tan = math.sin, math.cos, math.tan
        fn_asin, fn_acos, fn_atan = math.asin, math.acos, math.atan
    else:
        fn_sin = lambda x: math.sin(math.radians(x))
        fn_cos = lambda x: math.cos(math.radians(x))
        fn_tan = lambda x: math.tan(math.radians(x))
        fn_asin = lambda x: math.degrees(math.asin(x))
        fn_acos = lambda x: math.degrees(math.acos(x))
        fn_atan = lambda x: math.degrees(math.atan(x))

    entorno_seguro = {
        "sin": fn_sin,
        "cos": fn_cos,
        "tan": fn_tan,
        "asin": fn_asin,
        "acos": fn_acos,
        "atan": fn_atan,
        "sqrt": math.sqrt,
        "cbrt": lambda x: _raiz_n(3, x),
        "nthroot": _raiz_n,
        "log": math.log10,
        "ln": math.log,
        "fact": math.factorial,
        "factorial": math.factorial,
        "pi": math.pi,
        "e": math.e,
        "pow": pow,
        "abs": abs,
        "j": 1j,
        "rect_a_polar": lambda x, y: rect_a_polar(x, y, modo_radianes),
        "polar_a_rect": lambda m, a: polar_a_rect(m, a, modo_radianes),
    }
    try:
        expr_lista = _preprocesar_cientifica(expresion)
        resultado = eval(expr_lista, {"__builtins__": {}}, entorno_seguro)

        if isinstance(resultado, str):
            return resultado
        if isinstance(resultado, complex):
            real = round(resultado.real, 6)
            imag = round(resultado.imag, 6)
            if imag == 0:
                return str(real)
            signo = "+" if imag >= 0 else "-"
            return f"{real} {signo} j{abs(imag)}"
        if isinstance(resultado, float):
            limpio = round(resultado, 8)
            return str(int(limpio)) if limpio.is_integer() else str(limpio)
        return str(resultado)
    except ZeroDivisionError:
        return "Error: División entre cero"
    except ValueError as err:
        return f"Error matemático: {err}"
    except Exception as err:
        return f"Error de sintaxis: {err}"

def rect_a_polar(x: float, y: float, modo_radianes: bool = False) -> str:
    magnitud, angulo_rad = cmath.polar(complex(x, y))
    if modo_radianes:
        return f"{round(magnitud, 4)} ∠ {round(angulo_rad, 4)} rad"
    return f"{round(magnitud, 4)} ∠ {round(math.degrees(angulo_rad), 4)}°"

def polar_a_rect(magnitud: float, angulo: float, modo_radianes: bool = False) -> str:
    angulo_rad = angulo if modo_radianes else math.radians(angulo)
    z = cmath.rect(magnitud, angulo_rad)
    signo = "+" if z.imag >= 0 else "-"
    return f"{round(z.real, 4)} {signo} j{round(abs(z.imag), 4)}"

# ================= 2. BASES NUMÉRICAS Y CORRIMIENTO DE BITS =================
def operar_bases(val1: str, base1: int, operador: str, val2: str = "0", base2: int = 10) -> dict:
    try:
        num1 = int(str(val1).strip(), base1)
        num2 = int(str(val2).strip(), base2)
        operaciones = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "×": lambda a, b: a * b,
            "/": lambda a, b: a // b,
            "÷": lambda a, b: a // b,
            "<<": lambda a, b: a << b,
            ">>": lambda a, b: a >> b,
            "AND": lambda a, b: a & b,
            "OR": lambda a, b: a | b,
            "XOR": lambda a, b: a ^ b,
        }
        op_upper = operador.strip().upper()
        if op_upper not in operaciones:
            return {"error": f"Operador '{operador}' no soportado"}
        res = operaciones[op_upper](num1, num2)
        return {
            "DEC": str(res),
            "BIN": bin(res),
            "HEX": hex(res).upper().replace("0X", "0x"),
            "OCT": oct(res),
        }
    except Exception as err:
        return {"error": f"Error de conversión/cálculo: {err}"}

# ================= 3. ÁLGEBRA BOOLEANA, DE MORGAN Y TABLAS DE VERDAD =================
def _normalizar_booleana(expresion: str):
    s = expresion.upper().strip()
    s = s.replace("’", "'").replace("´", "'")
    s = s.replace("+", " OR ").replace("⊕", " XOR ")
    s = s.replace("·", " AND ").replace("*", " AND ").replace("×", " AND ")
    s = s.replace("~", " NOT ").replace("!", " NOT ")

    limpio_sin_ops = re.sub(r'\b(?:XNOR|NAND|NOR|XOR|AND|OR|NOT)\b', '', s)
    if re.search(r'[I-Z]', limpio_sin_ops):
        raise ValueError("Usa variables entre A y H (ej. A, B, C, D).")

    raw_tokens = re.findall(r'\b(?:XNOR|NAND|NOR|XOR|AND|OR|NOT)\b|[A-H01]|\(|\)|\'', s)
    if not raw_tokens:
        raise ValueError("Expresión vacía o caracteres no válidos.")

    tokens = []
    for tok in raw_tokens:
        if tok == "'":
            if not tokens:
                raise ValueError("Apóstrofe (') mal colocado.")
            if tokens[-1] == ")":
                nivel = 0
                idx = len(tokens) - 1
                while idx >= 0:
                    if tokens[idx] == ")":
                        nivel += 1
                    elif tokens[idx] == "(":
                        nivel -= 1
                        if nivel == 0:
                            break
                    idx -= 1
                if nivel != 0:
                    raise ValueError("Paréntesis desbalanceados.")
                tokens.insert(idx, "NOT")
            elif re.match(r'^[A-H01]$', tokens[-1]):
                var = tokens.pop()
                tokens.extend(["NOT", var])
            else:
                raise ValueError("El apóstrofe (') debe ir tras una variable o paréntesis.")
        else:
            tokens.append(tok)

    final_tokens = []
    for i, tok in enumerate(tokens):
        final_tokens.append(tok)
        if i + 1 < len(tokens):
            nxt = tokens[i + 1]
            es_fin_operando = bool(re.match(r'^[A-H01]$', tok)) or tok == ")"
            es_inicio_operando = bool(re.match(r'^[A-H01]$', nxt)) or nxt in ("(", "NOT")
            if es_fin_operando and es_inicio_operando:
                final_tokens.append("AND")

    variables = sorted({t for t in final_tokens if re.match(r'^[A-H]$', t)})
    if not variables:
        raise ValueError("Incluye al menos una variable (A, B, C, D).")

    expr_normalizada = " ".join(final_tokens)

    expr_py = expr_normalizada
    for _ in range(10):
        prev = expr_py
        expr_py = re.sub(r'(\([^()]+\)|NOT\s+[A-H01]|[A-H01])\s+NAND\s+(\([^()]+\)|NOT\s+[A-H01]|[A-H01])', r'(not (\1 and \2))', expr_py)
        expr_py = re.sub(r'(\([^()]+\)|NOT\s+[A-H01]|[A-H01])\s+NOR\s+(\([^()]+\)|NOT\s+[A-H01]|[A-H01])', r'(not (\1 or \2))', expr_py)
        expr_py = re.sub(r'(\([^()]+\)|NOT\s+[A-H01]|[A-H01])\s+XNOR\s+(\([^()]+\)|NOT\s+[A-H01]|[A-H01])', r'(not (bool(\1) ^ bool(\2)))', expr_py)
        if expr_py == prev:
            break

    expr_py = re.sub(r'\bXOR\b', '^', expr_py)
    expr_py = re.sub(r'\bAND\b', 'and', expr_py)
    expr_py = re.sub(r'\bOR\b', 'or', expr_py)
    expr_py = re.sub(r'\bNOT\b', 'not', expr_py)

    codigo_compilado = compile(expr_py, "<booleana>", "eval")
    def funcion_eval(*valores):
        env = {var: bool(val) for var, val in zip(variables, valores)}
        return int(bool(eval(codigo_compilado, {"__builtins__": {}}, env)))

    return expr_normalizada, variables, funcion_eval

def aplicar_demorgan(expr_norm: str) -> str:
    res = expr_norm
    for _ in range(5):
        prev = res
        res = re.sub(r'NOT\s*\(\s*([^()]+?)\s+AND\s+([^()]+?)\s*\)', r'(NOT \1 OR NOT \2)', res)
        res = re.sub(r'NOT\s*\(\s*([^()]+?)\s+OR\s+([^()]+?)\s*\)', r'(NOT \1 AND NOT \2)', res)
        res = re.sub(r'\bNOT\s+NOT\s+', '', res)
        if res == prev:
            break

    compacta = re.sub(r'\bNOT\s+([A-H])\b', r"\1'", res)
    compacta = re.sub(r'\s+AND\s+', '·', compacta)
    compacta = re.sub(r'\s+OR\s+', ' + ', compacta)
    return compacta

def evaluar_expresion_booleana(expresion: str, entradas_usuario: dict = None):
    try:
        expr_norm, variables, funcion_eval = _normalizar_booleana(expresion)
    except Exception as err:
        return 0, f"Error: {err}", ""

    entradas_usuario = entradas_usuario or {}
    args_puntual = [int(bool(entradas_usuario.get(v, 0))) for v in variables]
    try:
        salida_puntual = funcion_eval(*args_puntual)
    except Exception as err:
        return 0, f"Error de sintaxis: {err}", ""

    encabezado = " | ".join(variables) + " | SALIDA"
    lineas = [encabezado, "-" * len(encabezado)]
    minterminos = []

    for combinacion in product([0, 1], repeat=len(variables)):
        res = funcion_eval(*combinacion)
        lineas.append(" | ".join(str(v) for v in combinacion) + f" |   {res}")
        if res == 1:
            minterminos.append(combinacion)

    reducida = simplificar_minterminos(variables, minterminos)
    demorgan = aplicar_demorgan(expr_norm)

    orig_compacta = re.sub(r'\bNOT\s+([A-H])\b', r"\1'", expr_norm)
    orig_compacta = re.sub(r'\s+AND\s+', '·', orig_compacta)
    orig_compacta = re.sub(r'\s+OR\s+', ' + ', orig_compacta)

    if demorgan == orig_compacta:
        if " + " in reducida and reducida not in ("0 (Siempre Falso)", "1 (Siempre Verdadero)"):
            terminos = [t.strip("()") for t in reducida.split(" + ")]
            negados = [f"({t})'" if "·" in t else (t[:-1] if t.endswith("'") else f"{t}'") for t in terminos]
            demorgan = f"({' · '.join(negados)})'"
        elif "·" in reducida:
            factores = reducida.split("·")
            negados = [f[:-1] if f.endswith("'") else f"{f}'" for f in factores]
            demorgan = f"({' + '.join(negados)})'"

    resumen = (
        f"Ecuación Reducida:  {reducida}\n"
        f"Equiv. De Morgan:   {demorgan}"
    )
    return salida_puntual, resumen, "\n".join(lineas)

def simplificar_minterminos(variables, minterminos) -> str:
    n = len(variables)
    if not minterminos:
        return "0 (Siempre Falso)"
    if len(minterminos) == 2 ** n:
        return "1 (Siempre Verdadero)"
    grupos = {}
    for m in minterminos:
        grupos.setdefault(sum(m), set()).add(m)
    implicantes_primos = set()
    while grupos:
        nuevos_grupos = {}
        usados = set()
        claves = sorted(grupos.keys())
        for i in range(len(claves) - 1):
            for t1 in grupos[claves[i]]:
                for t2 in grupos[claves[i + 1]]:
                    diffs = [idx for idx in range(n) if t1[idx] != t2[idx]]
                    if len(diffs) == 1:
                        usados.add(t1)
                        usados.add(t2)
                        combinado = list(t1)
                        combinado[diffs[0]] = None
                        nuevos_grupos.setdefault(sum(1 for x in combinado if x == 1), set()).add(tuple(combinado))
        for g in grupos.values():
            for t in g:
                if t not in usados:
                    implicantes_primos.add(t)
        grupos = nuevos_grupos
    terminos_str = []
    cubiertos = set()
    for imp in sorted(implicantes_primos, key=lambda x: x.count(None), reverse=True):
        cubre_algo = False
        for m in minterminos:
            if m not in cubiertos and all(imp[i] is None or imp[i] == m[i] for i in range(n)):
                cubre_algo = True
                cubiertos.add(m)
        if cubre_algo:
            partes = [var if val == 1 else f"{var}'" for var, val in zip(variables, imp) if val is not None]
            terminos_str.append("·".join(partes))
    return " + ".join(terminos_str)