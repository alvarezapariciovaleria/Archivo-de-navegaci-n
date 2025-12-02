import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk

# =======================================================================================
# --------------------------  FUNCION CENTRAR VENTANA  ----------------------------------
# =======================================================================================

def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

# =======================================================================================
# ------------------------------ MENÚ HAMBURGUESA ---------------------------------------
# =======================================================================================

def abrir_menu_hamburguesa():
    menu = tk.Toplevel()
    menu.title("Menú")
    menu.configure(bg="#ffd3e0")
    centrar_ventana(menu, 300, 300)

    tk.Label(menu, text="☰ MENÚ", font=("Arial", 20, "bold"),
             bg="#ffd3e0").pack(pady=15)

    tk.Button(menu, text="👤 Mi Perfil", width=25, height=2, bg="#ff8fb3",
              command=abrir_perfil).pack(pady=10)

    tk.Button(menu, text="📄 Formulario de contacto", width=25, height=2, bg="#ff8fb3",
              command=abrir_formulario).pack(pady=10)

    tk.Button(menu, text="Cerrar menú", width=25, height=2,
              bg="#ff4d6d", fg="white", command=menu.destroy).pack(pady=20)

# =======================================================================================
# ------------------------------------ MI PERFIL ----------------------------------------
# =======================================================================================

def abrir_perfil():
    perfil = tk.Toplevel()
    perfil.title("Perfil de usuario")
    centrar_ventana(perfil, 400, 450)
    perfil.configure(bg="#ffe6ef")

    tk.Label(perfil, text="👤 Mi Perfil", font=("Arial", 20, "bold"),
             bg="#ffe6ef").pack(pady=20)

    campos = ["Correo electrónico:", "Contraseña actual:", "Nueva contraseña:"]
    entradas = {}

    for camp in campos:
        tk.Label(perfil, text=camp, bg="#ffe6ef").pack()
        entry = tk.Entry(perfil, width=30,
                         show="*" if "Contraseña" in camp else None)
        entry.pack(pady=5)
        entradas[camp] = entry

    def guardar():
        if any(entradas[c].get().strip() == "" for c in entradas):
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
        else:
            messagebox.showinfo("Éxito", "Cambios guardados correctamente.")
            for c in entradas:
                entradas[c].delete(0, tk.END)

    tk.Button(perfil, text="Guardar cambios", width=20,
              bg="#ff4d6d", fg="white", command=guardar).pack(pady=15)

    tk.Button(perfil, text="Cerrar", width=20, bg="#ff4d6d", fg="white",
              command=perfil.destroy).pack(pady=10)

# =======================================================================================
# --------------------------- FORMULARIO DE CONTACTO ------------------------------------
# =======================================================================================

def abrir_formulario():
    form = tk.Toplevel()
    form.title("Formulario de contacto")
    centrar_ventana(form, 450, 500)
    form.configure(bg="#ffe6ef")

    tk.Label(form, text="📄 Formulario de contacto", font=("Arial", 20, "bold"),
             bg="#ffe6ef").pack(pady=20)

    campos = ["Nombre", "Correo", "Asunto", "Mensaje"]
    entradas = {}

    for c in campos:
        tk.Label(form, text=f"{c}:", font=("Arial", 12), bg="#ffe6ef").pack()
        ent = tk.Entry(form, width=40)
        ent.pack(pady=5)
        entradas[c] = ent

    def enviar():
        if any(entradas[c].get().strip() == "" for c in campos):
            messagebox.showerror("Error", "Completa todos los campos.")
        else:
            messagebox.showinfo("Enviado", "Tu mensaje ha sido enviado con éxito.")
            for c in campos: entradas[c].delete(0, tk.END)

    tk.Button(form, text="Enviar", width=20, bg="#ff4d6d", fg="white",
              command=enviar).pack(pady=15)

    tk.Button(form, text="Cerrar", width=20, bg="#ff4d6d", fg="white",
              command=form.destroy).pack(pady=10)

# =======================================================================================
# ------------------------------------- LOGIN -------------------------------------------
# =======================================================================================

def abrir_login():
    global entrada_usuario, entrada_correo, entrada_password, login
    login = tk.Toplevel()
    login.title("Login")
    centrar_ventana(login, 400, 450)
    login.configure(bg="#ffc0cb")

    tk.Label(login, text="Inicio de sesión", font=("Arial", 20, "bold"),
             bg="#ffc0cb").pack(pady=10)

    tk.Label(login, text="Usuario:", bg="#ffc0cb").pack()
    entrada_usuario = tk.Entry(login, width=30)
    entrada_usuario.pack(pady=5)

    tk.Label(login, text="Correo electrónico:", bg="#ffc0cb").pack()
    entrada_correo = tk.Entry(login, width=30)
    entrada_correo.pack(pady=5)

    tk.Label(login, text="Contraseña:", bg="#ffc0cb").pack()
    entrada_password = tk.Entry(login, width=30, show="*")
    entrada_password.pack(pady=5)

    tk.Button(login, text="Ingresar", width=20,
              bg="#ff4d6d", fg="white", command=validar_login).pack(pady=15)

def validar_login():
    if entrada_usuario.get().lower() == "empleada" and \
       entrada_correo.get() == "valeria.alvarez@gmail.com" and \
       entrada_password.get() == "123":

        messagebox.showinfo("Bienvenido", "Acceso concedido")
        login.destroy()
        abrir_menu_principal()
    else:
        messagebox.showerror("Acceso denegado", "Datos incorrectos.")

# =======================================================================================
# ------------------------------------ MÓDULOS ------------------------------------------
# =======================================================================================

# ========= INVENTARIO =======================================================

def abrir_inventario():
    ventana = tk.Toplevel()
    ventana.title("Inventario de Productos")
    centrar_ventana(ventana, 700, 550)
    ventana.configure(bg="#ffe6ef")

    tk.Label(ventana, text="📦 Inventario de Productos",
             font=("Arial", 20, "bold"), bg="#ffe6ef").pack(pady=10)

    frame = tk.Frame(ventana, bg="#ffe6ef")
    frame.pack()

    labels = ["Código/ID", "Descripción", "Cantidad en stock", "Precio Unitario"]
    entries = {}

    for i, l in enumerate(labels):
        tk.Label(frame, text=l, bg="#ffe6ef").grid(row=i, column=0, pady=5)
        ent = tk.Entry(frame, width=32)
        ent.grid(row=i, column=1, pady=5)
        entries[l] = ent

    columnas = ("Código/ID","Descripción","Cantidad","Precio Unitario","Total")
    tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=8)
    tabla.pack(pady=20)

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, width=140)

    def agregar():
        datos = [entries[l].get() for l in labels]
        if any(d=="" for d in datos):
            messagebox.showerror("Error","Completa todos los campos.")
        else:
            try:
                cantidad = float(entries["Cantidad en stock"].get())
                precio = float(entries["Precio Unitario"].get())
                total = cantidad * precio
            except:
                return messagebox.showerror("Error","Cantidad o precio inválido.")
            tabla.insert("", tk.END, values=datos+[f"${total:.2f}"])
            for l in labels: entries[l].delete(0,tk.END)

    tk.Button(ventana, text="Agregar producto", bg="#ff4d6d", fg="white",
              width=20, command=agregar).pack()
    tk.Button(ventana, text="Cerrar", bg="#ff4d6d", fg="white",
              width=20, command=ventana.destroy).pack(pady=10)

# ========= FACTURAS PROVEEDORES ============================================

def abrir_facturas_proveedores():
    ventana = tk.Toplevel()
    ventana.title("Facturas de Proveedores")
    centrar_ventana(ventana, 750, 600)
    ventana.configure(bg="#e8eaff")

    tk.Label(ventana, text="📑 Facturas de Proveedores",
             font=("Arial", 20, "bold"), bg="#e8eaff").pack(pady=10)

    frame = tk.Frame(ventana, bg="#e8eaff")
    frame.pack()

    labels = ["Proveedor","Fecha","Descripción","Cantidad","Total factura","Método de pago"]
    entries = {}

    for i, l in enumerate(labels):
        tk.Label(frame, text=l, bg="#e8eaff").grid(row=i, column=0, pady=5)
        ent = tk.Entry(frame, width=40)
        ent.grid(row=i, column=1, pady=5) 
        entries[l] = ent

    tabla = ttk.Treeview(ventana, columns=labels,
                         show="headings", height=7)
    tabla.pack(pady=15)

    for col in labels:
        tabla.heading(col, text=col)
        tabla.column(col, width=125)

    def agregar():
        datos = [entries[l].get() for l in labels]
        if any(d=="" for d in datos):
            messagebox.showerror("Error","Completa todos los campos.")
        else:
            tabla.insert("", tk.END, values=datos)
            for l in labels: entries[l].delete(0,tk.END)

    tk.Button(ventana, text="Agregar factura", bg="#4d79ff", fg="white",
              width=20, command=agregar).pack()
    tk.Button(ventana, text="Cerrar", bg="#4d79ff", fg="white",
              width=20, command=ventana.destroy).pack(pady=10)

# ========= FACTURAS CLIENTES ===============================================

def abrir_facturas_clientes():
    ventana = tk.Toplevel()
    ventana.title("Facturas Clientes")
    centrar_ventana(ventana, 900, 600)
    ventana.configure(bg="#fff1e6")

    tk.Label(ventana, text="🧾 Facturas de Clientes",
             font=("Arial", 20, "bold"), bg="#fff1e6").pack(pady=10)

    frame = tk.Frame(ventana, bg="#fff1e6")
    frame.pack()

    labels = ["Nombre cliente","Dirección","Fecha",
              "Producto","Cantidad","Precio Unitario",
              "Total","Pago (Efectivo/Tarjeta)"]
    entries = {}

    for i, l in enumerate(labels):
        tk.Label(frame, text=l, bg="#fff1e6").grid(row=i, column=0, pady=5)
        ent = tk.Entry(frame, width=40)
        ent.grid(row=i, column=1, pady=5)
        entries[l]=ent

    tabla = ttk.Treeview(ventana, columns=labels,
                         show="headings", height=7)
    tabla.pack(pady=15)

    for col in labels:
        tabla.heading(col,text=col)
        tabla.column(col,width=120)

    def agregar():
        datos = [entries[l].get() for l in labels]
        if any(d=="" for d in datos):
            messagebox.showerror("Error","Completa todos los campos.")
        else:
            tabla.insert("",tk.END,values=datos)
            for l in labels: entries[l].delete(0,tk.END)

    tk.Button(ventana,text="Agregar factura",bg="#ff914d",
              fg="white",width=20,command=agregar).pack()
    tk.Button(ventana,text="Cerrar",bg="#ff914d",fg="white",
              width=20,command=ventana.destroy).pack(pady=10)

# ========= CONTROL DE PRODUCTOS ===========================================

def abrir_control_productos():
    ventana = tk.Toplevel()
    ventana.title("Control de Productos")
    centrar_ventana(ventana, 850, 580)
    ventana.configure(bg="#eaffea")

    tk.Label(ventana, text="⚙️ Control de Producción",
             font=("Arial", 20, "bold"), bg="#eaffea").pack(pady=10)

    frame = tk.Frame(ventana, bg="#eaffea")
    frame.pack()

    labels = ["Fecha producción","Descripción del producto",
              "Cantidad producida","Fecha caducidad",
              "Estado (En stock/Vendido)"]
    entries = {}

    for i, l in enumerate(labels):
        tk.Label(frame,text=l,bg="#eaffea").grid(row=i,column=0,pady=5)
        ent = tk.Entry(frame,width=40)
        ent.grid(row=i,column=1,pady=5)
        entries[l]=ent

    tabla = ttk.Treeview(ventana, columns=labels,
                         show="headings", height=7)
    tabla.pack(pady=15)

    for col in labels:
        tabla.heading(col,text=col)
        tabla.column(col,width=150)

    def agregar():
        datos=[entries[l].get() for l in labels]
        if any(d=="" for d in datos):
            messagebox.showerror("Error","Completa todos los campos.")
        else:
            tabla.insert("",tk.END,values=datos)
            for l in labels: entries[l].delete(0,tk.END)

    tk.Button(ventana,text="Registrar",bg="#3cb371",fg="white",
              width=20,command=agregar).pack()
    tk.Button(ventana,text="Cerrar",
              bg="#3cb371",fg="white",width=20,
              command=ventana.destroy).pack(pady=10)

# =======================================================================================
# -------------------------------- MENÚ PRINCIPAL ---------------------------------------
# =======================================================================================

def abrir_menu_principal():
    menu = tk.Toplevel()
    menu.title("Menú Principal")
    centrar_ventana(menu, 500, 500)
    menu.configure(bg="#ffe6ee")

    # ← Aquí agregamos el botón de menú hamburguesa ✔
    tk.Button(menu, text="☰", font=("Arial", 18, "bold"),
              bg="#ff4d6d", fg="white", width=3,
              command=abrir_menu_hamburguesa).place(x=20, y=20)

    tk.Label(menu, text="Menú Principal", font=("Arial", 22, "bold"),
             bg="#ffe6ee").pack(pady=50)

    tk.Button(menu, text="Inventario", width=30, height=2,
              bg="#ff99b4", command=abrir_inventario).pack(pady=8)

    tk.Button(menu, text="Facturas de proveedores",
              width=30, height=2, bg="#ff99b4",
              command=abrir_facturas_proveedores).pack(pady=8)

    tk.Button(menu, text="Facturas de clientes",
              width=30, height=2, bg="#ff99b4",
              command=abrir_facturas_clientes).pack(pady=8)

    tk.Button(menu, text="Registro de control de productos",
              width=30, height=2, bg="#ff99b4",
              command=abrir_control_productos).pack(pady=8)

# =======================================================================================
# -------------------------------- VENTANA PRINCIPAL ------------------------------------
# =======================================================================================

ventana = tk.Tk()
ventana.title("Cookies With Love")
centrar_ventana(ventana, 900, 700)
ventana.configure(bg="#ffb6c1")

# Imagen + título
frame_titulo = tk.Frame(ventana, bg="#ffb6c1")
frame_titulo.pack(pady=30)

try:
    imagen = Image.open(r"c:\Users\Hp\Pictures\foto.png")
    imagen = imagen.resize((120, 120))
    logo = ImageTk.PhotoImage(imagen)
    tk.Label(frame_titulo, image=logo, bg="#ffb6c1").pack(side="left", padx=10)
except:
    print("No se pudo cargar la imagen")

tk.Label(frame_titulo, text="Cookies With Love  🍪",
         font=("Arial", 30, "bold"), bg="#ffb6c1").pack(side="left")

tk.Label(ventana, text='"Cada galleta, un abrazo al corazón"',
         font=("Arial", 18, "italic"), bg="#ffb6c1").pack(pady=10)

frame_info = tk.Frame(ventana, bg="#ffe4ec", bd=3, relief="groove")
frame_info.pack(pady=20, padx=30, fill="both", expand=True)

tk.Label(frame_info, text="Misión", font=("Arial", 22, "bold"),
         bg="#ffe4ec").pack(pady=10)

tk.Label(frame_info,
         text="Ofrecer galletas artesanales hechas con amor, ingredientes de calidad\n"
              "y un toque casero que brinde momentos especiales a cada cliente.",
         font=("Arial", 14), bg="#ffe4ec", justify="center").pack(pady=5)

tk.Label(frame_info, text="Visión", font=("Arial", 22, "bold"),
         bg="#ffe4ec").pack(pady=10)

tk.Label(frame_info,
         text="Ser la empresa líder en repostería artesanal, reconocida por su sabor,\n"
              "calidad y por llenar de felicidad cada hogar.",
         font=("Arial", 14), bg="#ffe4ec", justify="center").pack(pady=5)

tk.Label(frame_info, text="Datos de la empresa", font=("Arial", 20, "bold"),
         bg="#ffe4ec").pack(pady=10)

tk.Label(frame_info,
         text="• Empresa: Cookies With Love\n"
              "• Dirección: Calle 117A poniente colonia Guadalupe Hidalgo, Puebla\n"
              "• Teléfono: 2214130809\n"
              "• Correo: cookieswithlove@gmail.com",
         font=("Arial", 14), bg="#ffe4ec", justify="left").pack(pady=5)

tk.Button(ventana, text="Ir a Login", bg="#ff4d6d", fg="white",
          width=20, command=abrir_login).pack(pady=20)

footer = tk.Frame(ventana, bg="#ffb6c1")
footer.pack(side="bottom", pady=10)

tk.Label(footer, text="Derechos reservados © Cookies With Love",
         bg="#ffb6c1", font=("Arial", 10)).pack(side="left", padx=10)

tk.Label(footer, text="📱 Instagram: Cookies_with_love",
         bg="#ffb6c1", font=("Arial", 10)).pack(side="left", padx=10)

ventana.mainloop()
