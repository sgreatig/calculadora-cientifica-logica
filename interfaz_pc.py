import tkinter as tk
from tkinter import ttk
from motor_calculo import evaluar_cientifica, evaluar_expresion_booleana, operar_bases

class CalculadoraApp:
    def __init__(self, root):
        self.root = root
        self.lang = "es"

        self.root.title("Calculadora Ingeniería & Lógica Digital - S-GReat-InG")
        self.root.geometry("500x735")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#1e1e2e", borderwidth=0)
        style.configure("TNotebook.Tab", background="#313244", foreground="white", padding=[11, 6], font=("Arial", 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", "#89b4fa")], foreground=[("selected", "#11111b")])

        top_bar = tk.Frame(root, bg="#1e1e2e")
        top_bar.pack(fill="x", padx=12, pady=(8, 0))
        tk.Label(top_bar, text="S-GReat-InG  |  v2.1", font=("Arial", 9, "bold"), bg="#1e1e2e", fg="#a6adc8").pack(side="left")
        self.btn_lang = tk.Button(
            top_bar, text="EN", font=("Arial", 9, "bold"), bg="#89b4fa", fg="#11111b",
            bd=0, padx=10, pady=2, cursor="hand2", command=self.alternar_idioma
        )
        self.btn_lang.pack(side="right")

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill="both", padx=10, pady=8)

        self.tab_cientifica = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab_logica = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab_bases = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab_guia = tk.Frame(self.notebook, bg="#1e1e2e")

        self.notebook.add(self.tab_cientifica, text="Científica")
        self.notebook.add(self.tab_logica, text="Booleana")
        self.notebook.add(self.tab_bases, text="Bases")
        self.notebook.add(self.tab_guia, text="? Guía")

        self.construir_cientifica()
        self.construir_logica()
        self.construir_bases()
        self.construir_guia()

    # ==================== CAJÓN DESPLEGABLE DE HISTORIAL ====================
    def _crear_cajon_historial(self, parent, callback_seleccion):
        estado = {"items": [], "visible": False}

        bar = tk.Frame(parent, bg="#1e1e2e")
        bar.pack(fill="x", padx=10, pady=(6, 0))

        btn_toggle = tk.Button(
            bar, text="🕒 Historial (0) ▼", font=("Arial", 9, "bold"),
            bg="#313244", fg="#89b4fa", bd=0, padx=8, pady=3, cursor="hand2"
        )
        btn_toggle.pack(side="right")

        drawer = tk.Frame(parent, bg="#11111b", bd=1, relief="solid")
        top_drawer = tk.Frame(drawer, bg="#11111b")
        top_drawer.pack(fill="x", padx=4, pady=(3, 0))

        lbl_hint = tk.Label(top_drawer, text="Clic en un cálculo para cargarlo:", font=("Arial", 8), bg="#11111b", fg="#a6adc8")
        lbl_hint.pack(side="left", padx=4)

        btn_clear = tk.Button(
            top_drawer, text="Limpiar", font=("Arial", 8, "bold"),
            bg="#D32F2F", fg="white", bd=0, padx=6, pady=1, cursor="hand2"
        )
        btn_clear.pack(side="right", padx=2)

        listbox = tk.Listbox(
            drawer, height=4, font=("Consolas", 9),
            bg="#11111b", fg="#a6e3a1", selectbackground="#1B4D3E", selectforeground="white",
            bd=0, highlightthickness=0, cursor="hand2"
        )
        listbox.pack(fill="x", padx=4, pady=4)

        def refrescar():
            listbox.delete(0, tk.END)
            for etiqueta_vis, valor_cargar in estado["items"]:
                listbox.insert(tk.END, f"  {etiqueta_vis}")
            tit = "History" if self.lang == "en" else "Historial"
            flecha = "▲" if estado["visible"] else "▼"
            btn_toggle.config(text=f"🕒 {tit} ({len(estado['items'])}) {flecha}")
            lbl_hint.config(text="Click an item to load:" if self.lang == "en" else "Clic en un cálculo para cargarlo:")
            btn_clear.config(text="Clear" if self.lang == "en" else "Limpiar")

        def toggle():
            estado["visible"] = not estado["visible"]
            if estado["visible"]:
                drawer.pack(fill="x", padx=10, pady=(2, 4), after=bar)
            else:
                drawer.pack_forget()
            refrescar()

        def limpiar():
            estado["items"].clear()
            refrescar()

        def al_seleccionar(event):
            sel = listbox.curselection()
            if not sel:
                return
            _, valor_cargar = estado["items"][sel[0]]
            callback_seleccion(valor_cargar)
            if estado["visible"]:
                toggle()

        def agregar(etiqueta_vis, valor_cargar):
            estado["items"].insert(0, (etiqueta_vis, valor_cargar))
            refrescar()

        btn_toggle.config(command=toggle)
        btn_clear.config(command=limpiar)
        listbox.bind("<<ListboxSelect>>", al_seleccionar)

        return {"agregar": agregar, "refrescar": refrescar}

    # ==================== PESTAÑA 1: CIENTÍFICA ====================
    def construir_cientifica(self):
        self.expresion = ""
        self.modo_angulo = "DEG"
        self.texto_pantalla = tk.StringVar()

        self.hist_sci = self._crear_cajon_historial(self.tab_cientifica, self._cargar_hist_sci)

        pantalla = tk.Entry(
            self.tab_cientifica, textvariable=self.texto_pantalla,
            font=("Consolas", 18, "bold"), bg="#11111b", fg="#a6e3a1",
            bd=0, justify="right", insertbackground="white"
        )
        pantalla.pack(fill="x", padx=10, pady=(6, 6), ipady=10)
        pantalla.bind("<Return>", lambda e: self.click_cientifica("="))

        self.lbl_pref = tk.Label(self.tab_cientifica, text="Prefijos SI:", font=("Arial", 9, "bold"), bg="#1e1e2e", fg="#f9e2af")
        self.lbl_pref.pack(anchor="w", padx=12)

        frame_pref = tk.Frame(self.tab_cientifica, bg="#1e1e2e")
        frame_pref.pack(fill="x", padx=8, pady=(2, 6))
        prefijos = [("p", "×10^-12"), ("n", "×10^-9"), ("µ", "×10^-6"), ("m", "×10^-3"), ("k", "×10^3"), ("M", "×10^6"), ("G", "×10^9"), ("T", "×10^12")]
        for idx, (sim, exp) in enumerate(prefijos):
            frame_pref.columnconfigure(idx, weight=1)
            tk.Button(
                frame_pref, text=sim, font=("Arial", 10, "bold"), bg="#1B4D3E", fg="#e2e8f0",
                activebackground="#23614E", activeforeground="white", bd=0,
                command=lambda e=exp: self.click_cientifica(e)
            ).grid(row=0, column=idx, sticky="nsew", padx=2, pady=2, ipady=2)

        frame_btn = tk.Frame(self.tab_cientifica, bg="#1e1e2e")
        frame_btn.pack(expand=True, fill="both", padx=8, pady=4)

        for r, peso in enumerate([1, 1, 1, 3, 3, 3, 3]):
            frame_btn.rowconfigure(r, weight=peso)
        for c in range(5):
            frame_btn.columnconfigure(c, weight=1)

        botones = [
            ("DEG", 0, 0), ("sin(", 0, 1), ("cos(", 0, 2), ("tan(", 0, 3), ("C", 0, 4),
            ("R→P(", 1, 0), ("asin(", 1, 1), ("acos(", 1, 2), ("atan(", 1, 3), ("⌫", 1, 4),
            ("√(", 2, 0), ("log(", 2, 1), ("ln(", 2, 2), ("fact(", 2, 3), ("^", 2, 4),
            ("7", 3, 0), ("8", 3, 1), ("9", 3, 2), ("÷", 3, 3), ("PAR_SPLIT", 3, 4),
            ("4", 4, 0), ("5", 4, 1), ("6", 4, 2), ("×", 4, 3), ("%", 4, 4),
            ("1", 5, 0), ("2", 5, 1), ("3", 5, 2), ("-", 5, 3), ("π", 5, 4),
            ("0", 6, 0), (".", 6, 1), (",", 6, 2), ("+", 6, 3), ("=", 6, 4)
        ]

        for texto, r, c in botones:
            if texto == "PAR_SPLIT":
                sub = tk.Frame(frame_btn, bg="#1e1e2e")
                sub.grid(row=r, column=c, sticky="nsew", padx=2, pady=2)
                sub.columnconfigure(0, weight=1)
                sub.columnconfigure(1, weight=1)
                sub.rowconfigure(0, weight=1)
                tk.Button(sub, text="(", font=("Arial", 11, "bold"), bg="#45475a", fg="#89b4fa", bd=0,
                          command=lambda: self.click_cientifica("(")).grid(row=0, column=0, sticky="nsew", padx=(0, 1))
                tk.Button(sub, text=")", font=("Arial", 11, "bold"), bg="#45475a", fg="#89b4fa", bd=0,
                          command=lambda: self.click_cientifica(")")).grid(row=0, column=1, sticky="nsew", padx=(1, 0))
                continue

            bg, fg = "#313244", "white"
            if texto in ["C", "⌫"]:
                bg, fg = "#D32F2F", "white"
            elif texto == "=":
                bg, fg = "#1B4D3E", "white"
            elif texto == "DEG":
                bg, fg = "#FFD54F", "#11111b"
            elif not (texto.isdigit() or texto in [".", ","]):
                bg, fg = "#45475a", "#89b4fa"

            btn = tk.Button(
                frame_btn, text=texto, font=("Arial", 11, "bold"),
                bg=bg, fg=fg, bd=0, activebackground="#585b70",
                command=lambda t=texto: self.click_cientifica(t)
            )
            btn.grid(row=r, column=c, sticky="nsew", padx=2, pady=2)
            if texto == "DEG":
                self.btn_deg = btn

    def _cargar_hist_sci(self, valor):
        self.expresion = valor
        self.texto_pantalla.set(self.expresion)

    def click_cientifica(self, valor):
        self.expresion = self.texto_pantalla.get()
        if valor == "DEG":
            self.modo_angulo = "RAD" if self.modo_angulo == "DEG" else "DEG"
            self.btn_deg.config(text=self.modo_angulo)
            return
        elif valor == "C":
            self.expresion = ""
        elif valor == "⌫":
            self.expresion = self.expresion[:-1]
        elif valor == "=":
            entrada_orig = self.expresion.strip()
            expr = (entrada_orig
                    .replace("×", "*")
                    .replace("÷", "/")
                    .replace("π", "pi")
                    .replace("√(", "sqrt(")
                    .replace("R→P(", "rect_a_polar("))
            res = str(evaluar_cientifica(expr, self.modo_angulo == "RAD"))
            if entrada_orig:
                val_reusar = res if (not res.startswith("Error") and "∠" not in res) else entrada_orig
                self.hist_sci["agregar"](f"{entrada_orig} = {res}", val_reusar)
            self.expresion = res
        else:
            self.expresion += valor
        self.texto_pantalla.set(self.expresion)

    # ==================== PESTAÑA 2: BOOLEANA ====================
    def construir_logica(self):
        self.hist_bool = self._crear_cajon_historial(self.tab_logica, self._cargar_hist_bool)

        self.lbl_bool_tit = tk.Label(self.tab_logica, text="Álgebra Booleana (Quine-McCluskey & De Morgan)", font=("Arial", 10, "bold"), bg="#1e1e2e", fg="#89b4fa")
        self.lbl_bool_tit.pack(pady=(4, 4))

        self.entry_bool = tk.Entry(self.tab_logica, font=("Consolas", 14, "bold"), bg="#11111b", fg="#6c7086", bd=0, justify="center", insertbackground="white")
        self.entry_bool.pack(fill="x", padx=12, pady=4, ipady=8)
        self.entry_bool.insert(0, "(A'BC) or (CD)")
        self.entry_bool.bind("<FocusIn>", lambda e: self._limpiar_placeholder(self.entry_bool))
        self.entry_bool.bind("<Return>", lambda e: self.procesar_booleana())

        f_bpad = tk.Frame(self.tab_logica, bg="#1e1e2e")
        f_bpad.pack(fill="x", padx=10, pady=4)
        teclas_bool = [
            ["A", "B", "C", "D", "'", "CLR"],
            ["(", ")", "and", "or", "xor", "⌫"]
        ]
        for r, fila in enumerate(teclas_bool):
            for c, t in enumerate(fila):
                f_bpad.columnconfigure(c, weight=1)
                es_borrado = t in ["CLR", "⌫"]
                es_op = t in ["and", "or", "xor", "'", "(", ")"]
                bg = "#D32F2F" if es_borrado else ("#45475a" if es_op else "#313244")
                fg = "white" if es_borrado else ("#89b4fa" if es_op else "white")
                tk.Button(
                    f_bpad, text="C" if t == "CLR" else t, font=("Arial", 10, "bold"), bg=bg, fg=fg, bd=0, pady=5,
                    command=lambda val=t: self.click_booleana(val)
                ).grid(row=r, column=c, sticky="nsew", padx=2, pady=2)

        self.btn_eval_bool = tk.Button(self.tab_logica, text="Evaluar y Reducir (=)", font=("Arial", 11, "bold"), bg="#1B4D3E", fg="white", bd=0, pady=6, command=self.procesar_booleana)
        self.btn_eval_bool.pack(fill="x", padx=12, pady=4)

        self.txt_bool = tk.Text(self.tab_logica, height=15, font=("Consolas", 10), bg="#11111b", fg="#f9e2af", bd=0, padx=10, pady=8)
        self.txt_bool.pack(fill="both", expand=True, padx=12, pady=(4, 8))
        self.procesar_booleana(guardar=False)

    def _cargar_hist_bool(self, expr):
        self.entry_bool.config(fg="#a6e3a1")
        self.entry_bool.delete(0, tk.END)
        self.entry_bool.insert(0, expr)
        self.procesar_booleana(guardar=False)

    def _limpiar_placeholder(self, widget):
        if widget.cget("fg") == "#6c7086":
            widget.delete(0, tk.END)
            widget.config(fg="#a6e3a1")

    def click_booleana(self, val):
        self._limpiar_placeholder(self.entry_bool)
        actual = self.entry_bool.get()
        if val == "CLR":
            actual = ""
        elif val == "⌫":
            actual = actual[:-1]
        elif val in ["and", "or", "xor"]:
            actual += f" {val} "
        else:
            actual += val
        self.entry_bool.delete(0, tk.END)
        self.entry_bool.insert(0, actual)

    def procesar_booleana(self, guardar=True):
        expr = self.entry_bool.get().strip()
        if not expr:
            return
        res = evaluar_expresion_booleana(expr)
        self.txt_bool.delete("1.0", tk.END)
        if isinstance(res, tuple) and len(res) == 3:
            salida, ecuaciones, tabla = res
            self.txt_bool.insert(tk.END, f"SALIDA ACTUAL: {salida}\n{ecuaciones}\n\n{tabla}")
            if guardar:
                red = ecuaciones.splitlines()[0].replace("Ecuación Reducida:", "").strip()
                self.hist_bool["agregar"](f"{expr}  =>  {red}", expr)
        else:
            self.txt_bool.insert(tk.END, str(res))

    # ==================== PESTAÑA 3: BASES NUMÉRICAS (AUTO-CONVERSIÓN + CORRIMIENTO) ====================
    def construir_bases(self):
        self.hist_base = self._crear_cajon_historial(self.tab_bases, self._cargar_hist_base)
        self.campo_base_activo = 1
        self.prev_base1 = "HEX"
        self.prev_base2 = "BIN"

        self.lbl_base_tit = tk.Label(self.tab_bases, text="Conversión Dinámica, Aritmética y Corrimiento (<< >>)", font=("Arial", 10, "bold"), bg="#1e1e2e", fg="#89b4fa")
        self.lbl_base_tit.pack(pady=(4, 4))

        # Operando 1 (al cambiar base en el selector, convierte automáticamente el contenido del Entry)
        f_in1 = tk.Frame(self.tab_bases, bg="#1e1e2e")
        f_in1.pack(fill="x", padx=12, pady=2)
        self.base1_var = tk.StringVar(value="HEX")
        cb1 = ttk.Combobox(f_in1, textvariable=self.base1_var, values=["DEC", "BIN", "HEX", "OCT"], width=5, state="readonly")
        cb1.pack(side="left", padx=(0, 6))
        cb1.bind("<<ComboboxSelected>>", lambda e: self._al_cambiar_selector_base(1))

        self.entry_b1 = tk.Entry(f_in1, font=("Consolas", 13, "bold"), bg="#11111b", fg="#6c7086", bd=0, insertbackground="white")
        self.entry_b1.pack(side="left", fill="x", expand=True, ipady=5)
        self.entry_b1.insert(0, "FF")
        self.entry_b1.bind("<FocusIn>", lambda e: (setattr(self, "campo_base_activo", 1), self._limpiar_placeholder(self.entry_b1)))
        self.entry_b1.bind("<Return>", lambda e: self.procesar_bases())

        # Operadores limpios: solo aritmética (+, -, ×, ÷) y corrimiento de bits (<<, >>)
        self.op_base_var = tk.StringVar(value="+")
        self.btns_op_base = {}
        f_op = tk.Frame(self.tab_bases, bg="#1e1e2e")
        f_op.pack(fill="x", padx=12, pady=5)
        ops_lista = ["+", "-", "×", "÷", "<<", ">>"]
        for idx, op in enumerate(ops_lista):
            f_op.columnconfigure(idx, weight=1)
            b = tk.Button(
                f_op, text=op, font=("Arial", 10, "bold"),
                bg="#1B4D3E" if op == "+" else "#45475a",
                fg="white" if op == "+" else "#89b4fa",
                bd=0, pady=5, cursor="hand2",
                command=lambda o=op: self._seleccionar_op_base(o)
            )
            b.grid(row=0, column=idx, sticky="nsew", padx=2)
            self.btns_op_base[op] = b

        # Operando 2 (también convierte automáticamente su contenido al cambiar su selector de base)
        f_in2 = tk.Frame(self.tab_bases, bg="#1e1e2e")
        f_in2.pack(fill="x", padx=12, pady=2)
        self.base2_var = tk.StringVar(value="BIN")
        cb2 = ttk.Combobox(f_in2, textvariable=self.base2_var, values=["DEC", "BIN", "HEX", "OCT"], width=5, state="readonly")
        cb2.pack(side="left", padx=(0, 6))
        cb2.bind("<<ComboboxSelected>>", lambda e: self._al_cambiar_selector_base(2))

        self.entry_b2 = tk.Entry(f_in2, font=("Consolas", 13, "bold"), bg="#11111b", fg="#6c7086", bd=0, insertbackground="white")
        self.entry_b2.pack(side="left", fill="x", expand=True, ipady=5)
        self.entry_b2.insert(0, "1010")
        self.entry_b2.bind("<FocusIn>", lambda e: (setattr(self, "campo_base_activo", 2), self._limpiar_placeholder(self.entry_b2)))
        self.entry_b2.bind("<Return>", lambda e: self.procesar_bases())

        # Teclado táctil hexadecimal/numérico
        f_numpad = tk.Frame(self.tab_bases, bg="#1e1e2e")
        f_numpad.pack(fill="x", padx=10, pady=5)
        teclas_base = [
            ["A", "B", "C", "D", "E", "F"],
            ["7", "8", "9", "4", "5", "6"],
            ["1", "2", "3", "0", "⌫", "CLR"]
        ]
        for r, fila in enumerate(teclas_base):
            for c, t in enumerate(fila):
                f_numpad.columnconfigure(c, weight=1)
                es_borrado = t in ["CLR", "⌫"]
                es_hex = t in ["A", "B", "C", "D", "E", "F"]
                bg = "#D32F2F" if es_borrado else ("#45475a" if es_hex else "#313244")
                fg = "white" if es_borrado else ("#89b4fa" if es_hex else "white")
                tk.Button(
                    f_numpad, text="C" if t == "CLR" else t, font=("Arial", 10, "bold"), bg=bg, fg=fg, bd=0, pady=4,
                    command=lambda val=t: self.click_bases(val)
                ).grid(row=r, column=c, sticky="nsew", padx=2, pady=2)

        self.btn_calc_base = tk.Button(self.tab_bases, text="Calcular (=)", font=("Arial", 11, "bold"), bg="#1B4D3E", fg="white", bd=0, pady=6, command=self.procesar_bases)
        self.btn_calc_base.pack(fill="x", padx=12, pady=3)

        self.txt_bases = tk.Text(self.tab_bases, height=9, font=("Consolas", 11), bg="#11111b", fg="#cdd6f4", bd=0, padx=12, pady=8)
        self.txt_bases.pack(fill="both", expand=True, padx=12, pady=(3, 8))
        self.procesar_bases(guardar=False)

    def _al_cambiar_selector_base(self, num_campo):
        mapa = {"DEC": 10, "BIN": 2, "HEX": 16, "OCT": 8}
        entry = self.entry_b1 if num_campo == 1 else self.entry_b2
        nueva_base_str = self.base1_var.get() if num_campo == 1 else self.base2_var.get()
        vieja_base_str = self.prev_base1 if num_campo == 1 else self.prev_base2

        texto_actual = entry.get().strip()
        if texto_actual:
            try:
                valor_entero = int(texto_actual, mapa[vieja_base_str])
                if nueva_base_str == "DEC":
                    convertido = str(valor_entero)
                elif nueva_base_str == "BIN":
                    convertido = bin(valor_entero)[2:] if valor_entero >= 0 else "-" + bin(valor_entero)[3:]
                elif nueva_base_str == "HEX":
                    convertido = hex(valor_entero)[2:].upper() if valor_entero >= 0 else "-" + hex(valor_entero)[3:].upper()
                elif nueva_base_str == "OCT":
                    convertido = oct(valor_entero)[2:] if valor_entero >= 0 else "-" + oct(valor_entero)[3:]
                entry.config(fg="#a6e3a1")
                entry.delete(0, tk.END)
                entry.insert(0, convertido)
            except ValueError:
                pass

        if num_campo == 1:
            self.prev_base1 = nueva_base_str
        else:
            self.prev_base2 = nueva_base_str
        self.procesar_bases(guardar=False)

    def _seleccionar_op_base(self, op):
        self.op_base_var.set(op)
        for k, btn in self.btns_op_base.items():
            if k == op:
                btn.config(bg="#1B4D3E", fg="white")
            else:
                btn.config(bg="#45475a", fg="#89b4fa")
        # Ejecutar cálculo inmediato al pulsar << o >> para ver el corrimiento al instante
        if op in ["<<", ">>"]:
            self.procesar_bases(guardar=True)

    def _cargar_hist_base(self, datos):
        v1, b1, op, v2, b2 = datos
        self.base1_var.set(b1)
        self.prev_base1 = b1
        self.base2_var.set(b2)
        self.prev_base2 = b2
        self._seleccionar_op_base(op)
        self.entry_b1.config(fg="#a6e3a1")
        self.entry_b1.delete(0, tk.END)
        self.entry_b1.insert(0, v1)
        self.entry_b2.config(fg="#a6e3a1")
        self.entry_b2.delete(0, tk.END)
        self.entry_b2.insert(0, v2)
        self.procesar_bases(guardar=False)

    def click_bases(self, val):
        target = self.entry_b1 if self.campo_base_activo == 1 else self.entry_b2
        self._limpiar_placeholder(target)
        actual = target.get()
        if val == "CLR":
            actual = ""
        elif val == "⌫":
            actual = actual[:-1]
        else:
            actual += val
        target.delete(0, tk.END)
        target.insert(0, actual)

    def procesar_bases(self, guardar=True):
        mapa_bases = {"DEC": 10, "BIN": 2, "HEX": 16, "OCT": 8}
        b1_str = self.base1_var.get()
        b2_str = self.base2_var.get()
        v1 = self.entry_b1.get().strip() or "0"
        v2 = self.entry_b2.get().strip() or "1"
        op_sel = self.op_base_var.get()

        res = operar_bases(v1, mapa_bases[b1_str], op_sel, v2, mapa_bases[b2_str])
        etiqueta = f"{v1}({b1_str}) {op_sel} {v2}({b2_str})"

        self.txt_bases.delete("1.0", tk.END)
        if isinstance(res, dict):
            self.txt_bases.insert(tk.END, "\n".join(f"{k}: {v}" for k, v in res.items()))
            if guardar and "DEC" in res:
                self.hist_base["agregar"](f"{etiqueta} = DEC {res['DEC']} | HEX {res.get('HEX', '')}", (v1, b1_str, op_sel, v2, b2_str))
        else:
            self.txt_bases.insert(tk.END, str(res))

    # ==================== PESTAÑA 4: GUÍA ====================
    def construir_guia(self):
        self.txt_guia = tk.Text(self.tab_guia, font=("Arial", 10), bg="#11111b", fg="#cdd6f4", bd=0, padx=12, pady=12, wrap="word")
        self.txt_guia.pack(fill="both", expand=True, padx=12, pady=12)
        self.actualizar_texto_guia()

    def actualizar_texto_guia(self):
        self.txt_guia.delete("1.0", tk.END)
        if self.lang == "es":
            guia = (
                "1. CIENTÍFICA E INGENIERÍA\n"
                "• Historial rápido (🕒): Disponible arriba en las 3 pestañas; haz clic para desplegar y tocar un cálculo para cargarlo.\n"
                "• DEG / RAD: Alterna grados y radianes.\n"
                "• Prefijos SI: Escala unidades (ej. 10k × 2m = 20).\n"
                "• Fasores: Usa R→P(3,4) con la tecla coma ',' para pasar a polar.\n"
                "• Porcentaje y Módulo (%): Si va tras un número solo (ej. 50% o 200×15%) calcula porcentaje; si va entre dos números (ej. 17%5) calcula el módulo o residuo entero (2).\n\n"
                "2. ÁLGEBRA BOOLEANA\n"
                "• Usa botones o teclado con variables A, B, C, D y apóstrofo (').\n"
                "• Reduce ecuaciones con Quine-McCluskey y Leyes de De Morgan.\n\n"
                "3. BASES NUMÉRICAS DINÁMICAS\n"
                "• Cambia el selector DEC/BIN/HEX/OCT para convertir el número en pantalla al instante.\n"
                "• Opera (+, -, ×, ÷) o aplica corrimiento de bits (<<, >>) entre distintas bases.\n\n"
                "Desarrollado por: S-GReat-InG — Ing. Sinuhé García"
            )
        else:
            guia = (
                "1. SCIENTIFIC & ENGINEERING\n"
                "• Quick History (🕒): Built into all 3 tabs; click to expand and tap any previous item to reload it.\n"
                "• DEG / RAD: Switch between degrees and radians.\n"
                "• SI Prefixes: Scale units (e.g. 10k × 2m = 20).\n"
                "• Phasors: Use R→P(3,4) with the comma ',' key for polar form.\n"
                "• Percent & Modulo (%): After a single number (e.g. 50% or 200×15%) computes percentage; between two numbers (e.g. 17%5) computes integer modulo/remainder (2).\n\n"
                "2. BOOLEAN ALGEBRA\n"
                "• Use keypad or keyboard with A, B, C, D and apostrophe (').\n"
                "• Simplifies equations via Quine-McCluskey & De Morgan's Laws.\n\n"
                "3. DYNAMIC NUMBER BASES\n"
                "• Switch DEC/BIN/HEX/OCT dropdowns to convert the input value on the fly.\n"
                "• Compute (+, -, ×, ÷) or bit shifts (<<, >>) across different bases.\n\n"
                "Developed by: S-GReat-InG — Eng. Sinuhé García"
            )
        self.txt_guia.insert(tk.END, guia)

    def alternar_idioma(self):
        self.lang = "en" if self.lang == "es" else "es"
        if self.lang == "en":
            self.btn_lang.config(text="ES")
            self.notebook.tab(0, text="Scientific")
            self.notebook.tab(1, text="Boolean")
            self.notebook.tab(2, text="Bases")
            self.notebook.tab(3, text="? Guide")
            self.lbl_pref.config(text="SI Prefixes:")
            self.lbl_bool_tit.config(text="Boolean Algebra (Quine-McCluskey & De Morgan)")
            self.btn_eval_bool.config(text="Evaluate & Simplify (=)")
            self.lbl_base_tit.config(text="Dynamic Conversion, Arithmetic & Bit Shift (<< >>)")
            self.btn_calc_base.config(text="Calculate (=)")
        else:
            self.btn_lang.config(text="EN")
            self.notebook.tab(0, text="Científica")
            self.notebook.tab(1, text="Booleana")
            self.notebook.tab(2, text="Bases")
            self.notebook.tab(3, text="? Guía")
            self.lbl_pref.config(text="Prefijos SI:")
            self.lbl_bool_tit.config(text="Álgebra Booleana (Quine-McCluskey & De Morgan)")
            self.btn_eval_bool.config(text="Evaluar y Reducir (=)")
            self.lbl_base_tit.config(text="Conversión Dinámica, Aritmética y Corrimiento (<< >>)")
            self.btn_calc_base.config(text="Calcular (=)")
        self.hist_sci["refrescar"]()
        self.hist_bool["refrescar"]()
        self.hist_base["refrescar"]()
        self.actualizar_texto_guia()

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraApp(root)
    root.mainloop()
