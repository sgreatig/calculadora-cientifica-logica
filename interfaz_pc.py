import tkinter as tk
from tkinter import ttk
from motor_calculo import evaluar_cientifica, evaluar_expresion_booleana, operar_bases

class CalculadoraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Ingeniería & Lógica Digital - Sinuhé Reátiga")
        self.root.geometry("510x660")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#1e1e2e", borderwidth=0)
        style.configure("TNotebook.Tab", background="#313244", foreground="white", padding=[8, 6], font=("Arial", 9, "bold"))
        style.map("TNotebook.Tab", background=[("selected", "#89b4fa")], foreground=[("selected", "#11111b")])

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill="both", padx=10, pady=10)

        self.tab_cientifica = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab_logica = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab_bases = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab_ayuda = tk.Frame(self.notebook, bg="#1e1e2e")

        self.notebook.add(self.tab_cientifica, text="Científica & Ing.")
        self.notebook.add(self.tab_logica, text="Álgebra Booleana")
        self.notebook.add(self.tab_bases, text="Bases & Bits")
        self.notebook.add(self.tab_ayuda, text="? Ayuda / Guía")

        self.construir_cientifica()
        self.construir_logica()
        self.construir_bases()
        self.construir_ayuda()

    # ================= PESTAÑA 1: INGENIERÍA Y CIENTÍFICA =================
    def construir_cientifica(self):
        self.expresion = ""
        self.es_resultado = False
        self.modo_radianes = False
        self.texto_pantalla = tk.StringVar()

        pantalla = tk.Entry(
            self.tab_cientifica, textvariable=self.texto_pantalla,
            font=("Consolas", 18, "bold"), bg="#11111b", fg="#a6e3a1",
            bd=0, justify="right", insertbackground="white"
        )
        pantalla.pack(fill="x", padx=10, pady=(12, 8), ipady=12)

        frame_info = tk.Frame(self.tab_cientifica, bg="#1e1e2e")
        frame_info.pack(fill="x", padx=12, pady=(0, 2))

        lbl_pref = tk.Label(
            frame_info, text="Prefijos SI (Escala Ingeniería):",
            font=("Arial", 9, "bold"), bg="#1e1e2e", fg="#f9e2af"
        )
        lbl_pref.pack(side="left")

        self.btn_modo_angular = tk.Button(
            frame_info, text="Modo: DEG", font=("Arial", 9, "bold"),
            bg="#89b4fa", fg="#11111b", bd=0, padx=10, pady=2,
            activebackground="#74c7ec", command=self.alternar_modo_angular
        )
        self.btn_modo_angular.pack(side="right")

        frame_prefijos = tk.Frame(self.tab_cientifica, bg="#1e1e2e")
        frame_prefijos.pack(fill="x", padx=8, pady=(2, 8))

        self.mapa_prefijos = {
            "p": "*10^-12",
            "n": "*10^-9",
            "µ": "*10^-6",
            "m": "*10^-3",
            "k": "*10^3",
            "M": "*10^6",
            "G": "*10^9",
            "T": "*10^12"
        }

        for idx, (simbolo, expansion) in enumerate(self.mapa_prefijos.items()):
            frame_prefijos.columnconfigure(idx, weight=1)
            btn_p = tk.Button(
                frame_prefijos, text=simbolo, font=("Arial", 11, "bold"),
                bg="#45475a", fg="#f9e2af", bd=0, activebackground="#585b70",
                command=lambda exp=expansion: self.click_cientifica(exp)
            )
            btn_p.grid(row=0, column=idx, sticky="nsew", padx=2, pady=2, ipady=4)

        frame_botones = tk.Frame(self.tab_cientifica, bg="#1e1e2e")
        frame_botones.pack(expand=True, fill="both", padx=8, pady=5)

        botones = [
            ["sin(", "cos(", "tan(", "log(", "C"],
            ["sin⁻¹(", "cos⁻¹(", "tan⁻¹(", "ln(", "←"],
            ["√(", "∛(", "ˣ√", "^", "n!"],
            ["7", "8", "9", "÷", "("],
            ["4", "5", "6", "×", ")"],
            ["1", "2", "3", "-", "R→P("],
            ["0", ".", "π", "+", "="]
        ]

        funciones_cientificas = {
            "sin(", "cos(", "tan(", "sin⁻¹(", "cos⁻¹(", "tan⁻¹(",
            "√(", "∛(", "ˣ√", "log(", "ln(", "n!", "^", "π", "R→P(", "P→R("
        }

        for r, fila in enumerate(botones):
            peso_fila = 1 if r < 3 else 2
            fuente_btn = ("Arial", 10, "bold") if r < 3 else ("Arial", 12, "bold")
            frame_botones.rowconfigure(r, weight=peso_fila)

            for c, texto in enumerate(fila):
                frame_botones.columnconfigure(c, weight=1)
                color_bg = "#313244"
                color_fg = "white"
                if texto in ["C", "←"]:
                    color_bg = "#f38ba8"
                    color_fg = "#11111b"
                elif texto == "=":
                    color_bg = "#a6e3a1"
                    color_fg = "#11111b"
                elif texto in funciones_cientificas:
                    color_bg = "#45475a"
                    color_fg = "#89b4fa"

                btn = tk.Button(
                    frame_botones, text=texto, font=fuente_btn,
                    bg=color_bg, fg=color_fg, bd=0, activebackground="#585b70",
                    command=lambda t=texto: self.click_cientifica(t)
                )
                btn.grid(row=r, column=c, sticky="nsew", padx=3, pady=2)

    def alternar_modo_angular(self):
        self.modo_radianes = not self.modo_radianes
        if self.modo_radianes:
            self.btn_modo_angular.config(text="Modo: RAD", bg="#fab387", fg="#11111b")
        else:
            self.btn_modo_angular.config(text="Modo: DEG", bg="#89b4fa", fg="#11111b")

    def click_cientifica(self, valor):
        funciones_envolventes = {
            "sin(", "cos(", "tan(", "sin⁻¹(", "cos⁻¹(", "tan⁻¹(",
            "√(", "∛(", "log(", "ln(", "R→P(", "P→R("
        }
        operadores_continuacion = {"+", "-", "×", "÷", "^", "ˣ√"}

        if valor == "C":
            self.expresion = ""
            self.es_resultado = False
        elif valor == "←":
            self.es_resultado = False
            for token in ["sin⁻¹(", "cos⁻¹(", "tan⁻¹(", "R→P(", "P→R(", "sin(", "cos(", "tan(", "log(", "ln(", "√(", "∛(", "ˣ√", "*10^-"]:
                if self.expresion.endswith(token):
                    self.expresion = self.expresion[:-len(token)]
                    break
            else:
                self.expresion = self.expresion[:-1]
        elif valor == "=":
            self.expresion = evaluar_cientifica(self.expresion, self.modo_radianes)
            self.es_resultado = not self.expresion.startswith("Error")
        elif self.es_resultado and self.expresion:
            if valor in funciones_envolventes:
                self.expresion = f"{valor}{self.expresion})"
                self.es_resultado = False
            elif valor == "n!":
                self.expresion = f"({self.expresion})!" if any(op in self.expresion for op in "+-×÷^ ") else f"{self.expresion}!"
                self.es_resultado = False
            elif valor in operadores_continuacion or valor.startswith("*10^"):
                self.expresion += valor
                self.es_resultado = False
            else:
                self.expresion = valor
                self.es_resultado = False
        else:
            if self.expresion.startswith("Error"):
                self.expresion = ""
            self.es_resultado = False
            if valor == "n!":
                self.expresion += "!"
            else:
                self.expresion += valor

        self.texto_pantalla.set(self.expresion)

    # ================= PESTAÑA 2: ÁLGEBRA BOOLEANA =================
    def construir_logica(self):
        tk.Label(
            self.tab_logica, text="Ecuación Booleana:",
            font=("Arial", 10, "bold"), bg="#1e1e2e", fg="#89b4fa"
        ).pack(anchor="w", padx=12, pady=(8, 2))

        frame_expr = tk.Frame(self.tab_logica, bg="#1e1e2e")
        frame_expr.pack(fill="x", padx=10, pady=(0, 6))

        self.entry_bool = tk.Entry(
            frame_expr,
            font=("Consolas", 14, "bold"), bg="#11111b", fg="#a6e3a1",
            bd=0, insertbackground="white"
        )
        self.entry_bool.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 5))
        self.entry_bool.bind("<Return>", lambda e: self.actualizar_logica())

        tk.Button(
            frame_expr, text="←", font=("Arial", 11, "bold"), width=3,
            bg="#f38ba8", fg="#11111b", bd=0, command=lambda: self.click_booleana("⌫")
        ).pack(side="left", fill="y", padx=2)

        tk.Button(
            frame_expr, text="C", font=("Arial", 10, "bold"), width=3,
            bg="#f38ba8", fg="#11111b", bd=0, command=lambda: self.click_booleana("CLEAR")
        ).pack(side="left", fill="y", padx=(2, 0))

        frame_vars = tk.Frame(self.tab_logica, bg="#1e1e2e")
        frame_vars.pack(fill="x", padx=10, pady=2)
        for idx, sim in enumerate(["A", "B", "C", "D", "'", "(", ")", "+"]):
            frame_vars.columnconfigure(idx, weight=1)
            tk.Button(
                frame_vars, text=sim, font=("Arial", 10, "bold"),
                bg="#45475a", fg="#f9e2af", bd=0, activebackground="#585b70",
                command=lambda s=sim: self.click_booleana(s)
            ).grid(row=0, column=idx, sticky="nsew", padx=2, ipady=3)

        frame_comp = tk.Frame(self.tab_logica, bg="#1e1e2e")
        frame_comp.pack(fill="x", padx=10, pady=4)
        for idx, comp in enumerate(["AND", "OR", "XOR", "NAND", "NOR", "XNOR", "NOT"]):
            frame_comp.columnconfigure(idx, weight=1)
            tk.Button(
                frame_comp, text=comp, font=("Arial", 9, "bold"),
                bg="#313244", fg="#89b4fa", bd=0, activebackground="#585b70",
                command=lambda c=comp: self.click_booleana(f" {c} ")
            ).grid(row=0, column=idx, sticky="nsew", padx=2, ipady=4)

        frame_inputs = tk.Frame(self.tab_logica, bg="#1e1e2e")
        frame_inputs.pack(fill="x", padx=10, pady=4)

        self.vars_estado = {
            "A": tk.IntVar(value=0),
            "B": tk.IntVar(value=0),
            "C": tk.IntVar(value=0),
            "D": tk.IntVar(value=0),
        }
        for letra, var_tk in self.vars_estado.items():
            tk.Checkbutton(
                frame_inputs, text=f"{letra}=1", variable=var_tk,
                font=("Arial", 10, "bold"), bg="#1e1e2e", fg="white",
                selectcolor="#313244", activebackground="#1e1e2e", activeforeground="white",
                command=self.actualizar_logica
            ).pack(side="left", padx=6)

        tk.Button(
            frame_inputs, text="Evaluar (=)", font=("Arial", 10, "bold"),
            bg="#a6e3a1", fg="#11111b", bd=0, padx=12, pady=4,
            command=self.actualizar_logica
        ).pack(side="right")

        self.lbl_resultado_logico = tk.Label(
            self.tab_logica, text="SALIDA ACTUAL: -",
            font=("Consolas", 14, "bold"), bg="#11111b", fg="#a6e3a1", pady=6
        )
        self.lbl_resultado_logico.pack(fill="x", padx=10, pady=(4, 2))

        frame_eq = tk.Frame(self.tab_logica, bg="#181825")
        frame_eq.pack(fill="x", padx=10, pady=2)

        scroll_eq = tk.Scrollbar(frame_eq)
        scroll_eq.pack(side="right", fill="y")

        self.txt_ecuaciones = tk.Text(
            frame_eq, height=4, font=("Consolas", 10, "bold"),
            bg="#181825", fg="#cdd6f4", bd=0, padx=10, pady=6,
            wrap="word", yscrollcommand=scroll_eq.set
        )
        self.txt_ecuaciones.pack(side="left", fill="x", expand=True)
        scroll_eq.config(command=self.txt_ecuaciones.yview)
        self._escribir_ecuaciones("Ecuación Reducida:  -\nEquiv. De Morgan:   -", "#cdd6f4")

        tk.Label(
            self.tab_logica, text="Tabla de Verdad Completa:",
            font=("Arial", 9, "bold"), bg="#1e1e2e", fg="#f9e2af"
        ).pack(anchor="w", padx=12, pady=(4, 1))

        frame_tabla = tk.Frame(self.tab_logica, bg="#11111b")
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=(0, 8))

        scroll_tabla = tk.Scrollbar(frame_tabla)
        scroll_tabla.pack(side="right", fill="y")

        self.txt_tabla = tk.Text(
            frame_tabla, height=6, font=("Consolas", 11),
            bg="#11111b", fg="#f9e2af", bd=0, padx=12, pady=6,
            yscrollcommand=scroll_tabla.set
        )
        self.txt_tabla.pack(side="left", fill="both", expand=True)
        scroll_tabla.config(command=self.txt_tabla.yview)

    def _escribir_ecuaciones(self, texto, color="#cdd6f4"):
        self.txt_ecuaciones.config(state="normal", fg=color)
        self.txt_ecuaciones.delete("1.0", tk.END)
        self.txt_ecuaciones.insert(tk.END, texto)
        self.txt_ecuaciones.config(state="disabled")

    def click_booleana(self, valor):
        self.entry_bool.focus_set()
        if valor == "CLEAR":
            self.entry_bool.delete(0, tk.END)
            self.lbl_resultado_logico.config(text="SALIDA ACTUAL: -", fg="#a6e3a1")
            self._escribir_ecuaciones("Ecuación Reducida:  -\nEquiv. De Morgan:   -", "#cdd6f4")
            self.txt_tabla.delete("1.0", tk.END)
        elif valor == "⌫":
            pos = self.entry_bool.index(tk.INSERT)
            if pos > 0:
                self.entry_bool.delete(pos - 1, pos)
        else:
            self.entry_bool.insert(tk.INSERT, valor)

    def actualizar_logica(self):
        expr = self.entry_bool.get()
        if not expr.strip():
            return

        entradas = {k: v.get() for k, v in self.vars_estado.items()}
        salida, resumen_ecuaciones, tabla = evaluar_expresion_booleana(expr, entradas)

        if resumen_ecuaciones.startswith("Error:"):
            self.lbl_resultado_logico.config(text="SALIDA: ERROR", fg="#f38ba8")
            self._escribir_ecuaciones(resumen_ecuaciones, "#f38ba8")
        else:
            self.lbl_resultado_logico.config(text=f"SALIDA ACTUAL: {salida}", fg="#a6e3a1")
            self._escribir_ecuaciones(resumen_ecuaciones, "#cdd6f4")
            self.txt_tabla.delete("1.0", tk.END)
            self.txt_tabla.insert(tk.END, tabla)

    # ================= PESTAÑA 3: BASES NUMÉRICAS Y CORRIMIENTO DE BITS =================
    def construir_bases(self):
        tk.Label(
            self.tab_bases, text="Aritmética Multibase y Corrimiento de Bits",
            font=("Arial", 11, "bold"), bg="#1e1e2e", fg="#89b4fa"
        ).pack(anchor="w", padx=12, pady=(10, 6))

        frame_op1 = tk.Frame(self.tab_bases, bg="#1e1e2e")
        frame_op1.pack(fill="x", padx=12, pady=3)
        tk.Label(frame_op1, text="Valor 1:", font=("Arial", 10, "bold"), bg="#1e1e2e", fg="#cdd6f4", width=8, anchor="w").pack(side="left")

        self.entry_b_val1 = tk.Entry(frame_op1, font=("Consolas", 13, "bold"), bg="#11111b", fg="#a6e3a1", bd=0, insertbackground="white")
        self.entry_b_val1.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
        self.entry_b_val1.bind("<Return>", lambda e: self.calcular_bases_ui())

        self.base1_var = tk.IntVar(value=10)
        for nombre, b_val in [("DEC", 10), ("BIN", 2), ("HEX", 16), ("OCT", 8)]:
            tk.Radiobutton(
                frame_op1, text=nombre, variable=self.base1_var, value=b_val,
                indicatoron=False, width=4, font=("Arial", 9, "bold"),
                bg="#313244", fg="white", selectcolor="#89b4fa",
                command=self.calcular_bases_ui
            ).pack(side="left", padx=1)

        frame_oper = tk.Frame(self.tab_bases, bg="#1e1e2e")
        frame_oper.pack(fill="x", padx=12, pady=8)
        tk.Label(frame_oper, text="Operador:", font=("Arial", 10, "bold"), bg="#1e1e2e", fg="#f9e2af", width=8, anchor="w").pack(side="left")

        self.oper_base_var = tk.StringVar(value="+")
        for op in ["+", "-", "×", "÷", "<<", ">>", "AND", "OR", "XOR"]:
            tk.Radiobutton(
                frame_oper, text=op, variable=self.oper_base_var, value=op,
                indicatoron=False, width=4, font=("Arial", 9, "bold"),
                bg="#45475a", fg="#f9e2af", selectcolor="#fab387",
                command=self.calcular_bases_ui
            ).pack(side="left", padx=1)

        frame_op2 = tk.Frame(self.tab_bases, bg="#1e1e2e")
        frame_op2.pack(fill="x", padx=12, pady=3)
        tk.Label(frame_op2, text="Valor 2:", font=("Arial", 10, "bold"), bg="#1e1e2e", fg="#cdd6f4", width=8, anchor="w").pack(side="left")

        self.entry_b_val2 = tk.Entry(frame_op2, font=("Consolas", 13, "bold"), bg="#11111b", fg="#a6e3a1", bd=0, insertbackground="white")
        self.entry_b_val2.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
        self.entry_b_val2.insert(0, "0")
        self.entry_b_val2.bind("<Return>", lambda e: self.calcular_bases_ui())

        self.base2_var = tk.IntVar(value=10)
        for nombre, b_val in [("DEC", 10), ("BIN", 2), ("HEX", 16), ("OCT", 8)]:
            tk.Radiobutton(
                frame_op2, text=nombre, variable=self.base2_var, value=b_val,
                indicatoron=False, width=4, font=("Arial", 9, "bold"),
                bg="#313244", fg="white", selectcolor="#89b4fa",
                command=self.calcular_bases_ui
            ).pack(side="left", padx=1)

        frame_acciones_b = tk.Frame(self.tab_bases, bg="#1e1e2e")
        frame_acciones_b.pack(fill="x", padx=12, pady=(10, 6))

        tk.Button(
            frame_acciones_b, text="Limpiar (C)", font=("Arial", 10, "bold"),
            bg="#f38ba8", fg="#11111b", bd=0, padx=14, pady=6,
            command=self.limpiar_bases_ui
        ).pack(side="left")

        tk.Button(
            frame_acciones_b, text="Calcular / Convertir (=)", font=("Arial", 10, "bold"),
            bg="#a6e3a1", fg="#11111b", bd=0, padx=18, pady=6,
            command=self.calcular_bases_ui
        ).pack(side="right")

        self.lbl_error_bases = tk.Label(
            self.tab_bases, text="Tip: Deja Valor 2 en 0 para convertir directamente Valor 1 a las 4 bases.",
            font=("Arial", 8, "italic"), bg="#1e1e2e", fg="#a6adc8"
        )
        self.lbl_error_bases.pack(anchor="w", padx=12, pady=(0, 6))

        self.res_bases_vars = {}
        for etiqueta, clave, color in [
            ("DECIMAL (Base 10):", "DEC", "#a6e3a1"),
            ("BINARIO (Base 2):", "BIN", "#89b4fa"),
            ("HEXADECIMAL (Base 16):", "HEX", "#f9e2af"),
            ("OCTAL (Base 8):", "OCT", "#fab387"),
        ]:
            frame_res = tk.Frame(self.tab_bases, bg="#181825")
            frame_res.pack(fill="x", padx=12, pady=4)

            tk.Label(
                frame_res, text=etiqueta, font=("Arial", 9, "bold"),
                bg="#181825", fg="#cdd6f4", width=21, anchor="w", padx=8
            ).pack(side="left")

            var_res = tk.StringVar(value="-")
            self.res_bases_vars[clave] = var_res
            ent_res = tk.Entry(
                frame_res, textvariable=var_res, font=("Consolas", 13, "bold"),
                bg="#11111b", fg=color, readonlybackground="#11111b",
                bd=0, state="readonly", justify="right"
            )
            ent_res.pack(side="left", fill="x", expand=True, ipady=6, padx=6, pady=4)

    def limpiar_bases_ui(self):
        self.entry_b_val1.delete(0, tk.END)
        self.entry_b_val2.delete(0, tk.END)
        self.entry_b_val2.insert(0, "0")
        self.lbl_error_bases.config(text="Tip: Deja Valor 2 en 0 para convertir directamente Valor 1 a las 4 bases.", fg="#a6adc8")
        for var in self.res_bases_vars.values():
            var.set("-")

    def calcular_bases_ui(self):
        v1 = self.entry_b_val1.get().strip()
        if not v1:
            return
        v2 = self.entry_b_val2.get().strip() or "0"
        b1 = self.base1_var.get()
        b2 = self.base2_var.get()
        op = self.oper_base_var.get()

        resultado = operar_bases(v1, b1, op, v2, b2)
        if "error" in resultado:
            self.lbl_error_bases.config(text=resultado["error"], fg="#f38ba8")
            for var in self.res_bases_vars.values():
                var.set("ERROR")
        else:
            self.lbl_error_bases.config(text="Resultado listo (puedes seleccionar y copiar cualquier base):", fg="#a6e3a1")
            for clave in ("DEC", "BIN", "HEX", "OCT"):
                self.res_bases_vars[clave].set(resultado[clave])

    # ================= PESTAÑA 4: GUÍA RÁPIDA PARA ESTUDIANTES =================
    def construir_ayuda(self):
        tk.Label(
            self.tab_ayuda, text="Guía Rápida de Uso — Ingeniería & Lógica",
            font=("Arial", 11, "bold"), bg="#1e1e2e", fg="#89b4fa"
        ).pack(anchor="w", padx=12, pady=(10, 4))

        # Botones de ejemplos interactivos para aprender probando
        frame_demos = tk.Frame(self.tab_ayuda, bg="#1e1e2e")
        frame_demos.pack(fill="x", padx=10, pady=(0, 6))

        tk.Button(
            frame_demos, text="Probar Fasor R→P", font=("Arial", 8, "bold"),
            bg="#45475a", fg="#f9e2af", bd=0, padx=8, pady=4,
            command=self._demo_fasor
        ).pack(side="left", padx=2, expand=True, fill="x")

        tk.Button(
            frame_demos, text="Probar Ecuación Booleana", font=("Arial", 8, "bold"),
            bg="#45475a", fg="#a6e3a1", bd=0, padx=8, pady=4,
            command=self._demo_booleana
        ).pack(side="left", padx=2, expand=True, fill="x")

        tk.Button(
            frame_demos, text="Probar Conversión HEX", font=("Arial", 8, "bold"),
            bg="#45475a", fg="#89b4fa", bd=0, padx=8, pady=4,
            command=self._demo_bases
        ).pack(side="left", padx=2, expand=True, fill="x")

        frame_txt = tk.Frame(self.tab_ayuda, bg="#11111b")
        frame_txt.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        scroll_ayuda = tk.Scrollbar(frame_txt)
        scroll_ayuda.pack(side="right", fill="y")

        txt_ayuda = tk.Text(
            frame_txt, font=("Consolas", 9), bg="#11111b", fg="#cdd6f4",
            bd=0, padx=12, pady=10, wrap="word", yscrollcommand=scroll_ayuda.set
        )
        txt_ayuda.pack(side="left", fill="both", expand=True)
        scroll_ayuda.config(command=txt_ayuda.yview)

        manual = (
            "1. PESTAÑA CIENTÍFICA E INGENIERÍA\n"
            "--------------------------------------------------\n"
            "• Modo Angular (DEG / RAD): Usa el botón superior derecho para alternar entre grados (DEG) y radianes (RAD).\n"
            "• Prefijos SI: Toca p, n, µ, m, k, M, G, T para escalar valores de electrónica (ej. 10k × 2m = 20).\n"
            "• Raíces y Factorial:\n"
            "  - √(81) -> 9  |  ∛(27) -> 3  |  n!: 5! -> 120\n"
            "  - Raíz n-ésima (ˣ√): Escribe índice + ˣ√ + número (ej. 4ˣ√16 -> 2).\n"
            "• Fasores (Circuitos AC):\n"
            "  - Rectangular a Polar: R→P(3,4) -> 5.0 ∠ 53.1301°\n"
            "  - Polar a Rectangular: P→R(5,53.13) -> 3.0 + j4.0\n"
            "• Encadenar resultados: Si tienes un resultado en pantalla y tocas sin(, √( o ∛(, encierra el resultado automáticamente.\n\n"
            "2. PESTAÑA ÁLGEBRA BOOLEANA Y COMPUERTAS\n"
            "--------------------------------------------------\n"
            "• Escribe ecuaciones usando variables A, B, C, D y el apóstrofe (') para negar (ej. A' es NOT A).\n"
            "• Soporta producto implícito y operadores:\n"
            "  Ejemplo: (A'BC) or (CD)   o   (AB') XOR (C'D)\n"
            "• Marca las casillas A=1, B=1, C=1, D=1 y presiona 'Evaluar (=)' para obtener:\n"
            "  1) La salida lógica puntual (0 o 1).\n"
            "  2) La ecuación mínima simplificada (Quine-McCluskey).\n"
            "  3) Su equivalencia por Leyes de De Morgan.\n"
            "  4) La tabla de verdad completa.\n\n"
            "3. PESTAÑA BASES & BITS (SISTEMAS DIGITALES)\n"
            "--------------------------------------------------\n"
            "• Conversión rápida: Escribe un número en Valor 1, elige su base (DEC, BIN, HEX, OCT), deja Valor 2 en 0 y presiona 'Calcular / Convertir (=)'.\n"
            "• Operaciones entre distintas bases: Puedes sumar, restar, multiplicar, dividir o aplicar corrimiento de bits (<<, >>) y compuertas bitwise (AND, OR, XOR) mezclando bases distintas (ej. BIN + HEX).\n\n"
            "Desarrollado por: Ing. Sinuhé de Jesús García Reátiga"
        )
        txt_ayuda.insert(tk.END, manual)
        txt_ayuda.config(state="disabled")

    def _demo_fasor(self):
        self.notebook.select(self.tab_cientifica)
        self.expresion = "R→P(3,4)"
        self.es_resultado = False
        self.texto_pantalla.set(self.expresion)

    def _demo_booleana(self):
        self.notebook.select(self.tab_logica)
        self.entry_bool.delete(0, tk.END)
        self.entry_bool.insert(0, "(A'BC) or (CD)")
        self.actualizar_logica()

    def _demo_bases(self):
        self.notebook.select(self.tab_bases)
        self.entry_b_val1.delete(0, tk.END)
        self.entry_b_val1.insert(0, "FF")
        self.base1_var.set(16)
        self.oper_base_var.set("+")
        self.entry_b_val2.delete(0, tk.END)
        self.entry_b_val2.insert(0, "0")
        self.base2_var.set(10)
        self.calcular_bases_ui()

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraApp(root)
    root.mainloop()