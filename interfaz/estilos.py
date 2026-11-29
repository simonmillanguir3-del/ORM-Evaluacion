from tkinter import ttk


FONDO = "#EEF5FF"
AZUL_CLARO = "#DCEAFF"
AZUL = "#1959A9"
AZUL_OSCURO = "#163A67"
TEXTO = "#153052"
BLANCO = "#FFFFFF"


def aplicar_tema_azul(ventana):
    ventana.configure(background=FONDO)
    estilo = ttk.Style(ventana)
    estilo.theme_use("clam")
    estilo.configure(".", background=FONDO, foreground=TEXTO)
    estilo.configure("Cabecera.TFrame", background=AZUL_OSCURO)
    estilo.configure("Titulo.TLabel", background=AZUL_OSCURO, foreground=BLANCO,
                     font=("Arial", 20, "bold"))
    estilo.configure("Demo.TLabel", background=AZUL_OSCURO, foreground=AZUL_CLARO)

    estilo.configure("TNotebook", borderwidth=0, tabmargins=(0, 0, 0, 4))
    estilo.configure("TNotebook.Tab", background=AZUL_CLARO, padding=(12, 6))
    estilo.map("TNotebook.Tab", background=[("selected", AZUL), ("active", "#C5DEFF")],
               foreground=[("selected", BLANCO)])

    estilo.configure("TLabelframe", bordercolor="#B1CBEA")
    estilo.configure("TLabelframe.Label", foreground=AZUL_OSCURO)
    estilo.configure("TEntry", fieldbackground=BLANCO, bordercolor="#B1CBEA")
    estilo.configure("TCombobox", fieldbackground=BLANCO, bordercolor="#B1CBEA")
    estilo.map("TCombobox", fieldbackground=[("disabled", "#E4EBF5"), ("readonly", BLANCO)])

    estilo.configure("TButton", background=AZUL_CLARO, bordercolor="#B1CBEA", padding=(8, 4))
    estilo.map("TButton", background=[("disabled", "#E4EBF5"), ("active", "#C5DEFF")])
    estilo.configure("Accion.TButton", background=AZUL, foreground=BLANCO, bordercolor=AZUL)
    estilo.map("Accion.TButton", background=[("disabled", "#E4EBF5"), ("active", "#124782")],
               foreground=[("disabled", "#4F6480")])

    estilo.configure("Treeview", background=BLANCO, fieldbackground=BLANCO,
                     foreground=TEXTO, rowheight=25, bordercolor="#B1CBEA")
    estilo.configure("Treeview.Heading", background=AZUL_CLARO, foreground=AZUL_OSCURO,
                     font=("Arial", 9, "bold"), padding=(4, 4))
    estilo.map("Treeview.Heading", background=[("active", "#C5DEFF")])
    estilo.map("Treeview", background=[("selected", AZUL)], foreground=[("selected", BLANCO)])
