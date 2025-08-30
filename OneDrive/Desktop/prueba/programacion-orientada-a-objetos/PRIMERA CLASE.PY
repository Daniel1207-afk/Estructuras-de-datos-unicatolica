import tkinter as tk
from tkinter import messagebox

contacts = []

def validate_email(email):
    # Verificar si el correo contiene "@"
    return "@" in email

def validate_phone(phone):
    # Verificar si el teléfono contiene solo números
    return phone.isdigit()

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()

    # Validar campos obligatorios
    if not name or not phone or not email:
        messagebox.showwarning("Error", "Nombre, teléfono y correo son obligatorios.")
        return

    # Validar correo electrónico
    if not validate_email(email):
        messagebox.showwarning("Error", "El correo electrónico debe contener el símbolo '@'.")
        return

    # Validar teléfono
    if not validate_phone(phone):
        messagebox.showwarning("Error", "El teléfono solo puede contener números.")
        return

    # Preguntar si desea agregar una dirección
    add_address = messagebox.askyesno("Dirección", "¿Desea agregar una dirección?")

    if add_address:
        # Mostrar campo de dirección
        address_window = tk.Toplevel(root)
        address_window.title("Agregar Dirección")
        address_window.geometry("300x100")

        tk.Label(address_window, text="Dirección:").pack()
        address_entry = tk.Entry(address_window, width=30)
        address_entry.pack(pady=10)

        def save_address():
            address = address_entry.get()
            if address:
                contacts.append({'Nombre': name, 'Teléfono': phone, 'Correo': email, 'Dirección': address, 'Veces buscado': 0})
                messagebox.showinfo("Éxito", "Contacto agregado con dirección.")
            else:
                contacts.append({'Nombre': name, 'Teléfono': phone, 'Correo': email, 'Dirección': "No especificada", 'Veces buscado': 0})
                messagebox.showinfo("Éxito", "Contacto agregado sin dirección.")
            address_window.destroy()
            clear_entries()

        tk.Button(address_window, text="Guardar", command=save_address).pack()
    else:
        # Guardar contacto sin dirección
        contacts.append({'Nombre': name, 'Teléfono': phone, 'Correo': email, 'Dirección': "No especificada", 'Veces buscado': 0})
        messagebox.showinfo("Éxito", "Contacto agregado sin dirección.")
        clear_entries()

def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

def show_contacts():
    contact_list.delete(0, tk.END)
    if contacts:
        # Ordenar contactos por el número de veces que han sido buscados
        sorted_contacts = sorted(contacts, key=lambda x: x['Veces buscado'], reverse=True)
        for contact in sorted_contacts:
            if contact['Veces buscado'] > 0:
                contact_list.insert(tk.END, f"(*) {contact['Nombre']} - {contact['Teléfono']} - {contact['Correo']} - {contact['Dirección']} (Buscado {contact['Veces buscado']} veces)")
            else:
                contact_list.insert(tk.END, f"{contact['Nombre']} - {contact['Teléfono']} - {contact['Correo']} - {contact['Dirección']}")
    else:
        messagebox.showinfo("Info", "No hay contactos guardados.")

def search_contact():
    search_name = search_entry.get()
    found = [c for c in contacts if c['Nombre'].lower() == search_name.lower()]

    contact_list.delete(0, tk.END)
    if found:
        for contact in found:
            contact['Veces buscado'] += 1  # Incrementar el contador de veces buscado
            contact_list.insert(tk.END, f"{contact['Nombre']} - {contact['Teléfono']} - {contact['Correo']} - {contact['Dirección']} (Buscado {contact['Veces buscado']} veces)")
    else:
        messagebox.showinfo("Resultado", "Contacto no encontrado.")

# Configuración de la ventana principal
root = tk.Tk()
root.title("Lista de Contactos")
root.geometry("500x600")  # Aumentamos el tamaño de la ventana
root.resizable(True, True)  # Permitir redimensionar la ventana

# Sección para agregar contacto
tk.Label(root, text="Nombre:").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Teléfono:").pack()
phone_entry = tk.Entry(root)
phone_entry.pack()

tk.Label(root, text="Correo:").pack()
email_entry = tk.Entry(root)
email_entry.pack()

tk.Button(root, text="Agregar Contacto", command=add_contact).pack(pady=10)

# Sección para mostrar contactos
tk.Button(root, text="Mostrar Contactos", command=show_contacts).pack(pady=5)

# Sección para buscar contacto
tk.Label(root, text="Buscar por nombre:").pack()
search_entry = tk.Entry(root)
search_entry.pack()

tk.Button(root, text="Buscar Contacto", command=search_contact).pack(pady=5)

# Lista para mostrar contactos
contact_list = tk.Listbox(root, width=70, height=20)  # Aumentamos el tamaño del Listbox
contact_list.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)  # Expandir y llenar el espacio disponible

root.mainloop()