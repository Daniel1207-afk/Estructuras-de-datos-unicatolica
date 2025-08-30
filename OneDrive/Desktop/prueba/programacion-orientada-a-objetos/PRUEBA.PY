import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.font import Font

contacts = []

class ContactApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Agenda de Contactos")
        self.root.geometry("600x700")
        self.root.configure(bg='#f0f0f0')
        
        # Configurar estilo
        self.style = ttk.Style()
        self.style.configure('TLabel', font=('Helvetica', 10))
        self.style.configure('TEntry', font=('Helvetica', 10))
        self.style.configure('TButton', font=('Helvetica', 10))
        
        # Frame principal
        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        title_font = Font(family="Helvetica", size=16, weight="bold")
        title = ttk.Label(main_frame, text="Gestión de Contactos", font=title_font)
        title.pack(pady=10)
        
        # Frame para formulario
        form_frame = ttk.LabelFrame(main_frame, text="Nuevo Contacto", padding="10")
        form_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos del formulario
        self.create_form_field(form_frame, "Nombre:", 0)
        self.create_form_field(form_frame, "Teléfono:", 1)
        self.create_form_field(form_frame, "Correo:", 2)
        
        # Botón de agregar
        add_btn = ttk.Button(form_frame, text="Agregar Contacto", command=self.add_contact)
        add_btn.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Frame para búsqueda
        search_frame = ttk.LabelFrame(main_frame, text="Buscar Contacto", padding="10")
        search_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Campo de búsqueda
        ttk.Label(search_frame, text="Buscar por nombre:").pack(side=tk.LEFT, padx=5)
        self.search_entry = ttk.Entry(search_frame)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        ttk.Button(search_frame, text="Buscar", command=self.search_contact).pack(side=tk.LEFT, padx=5)
        ttk.Button(search_frame, text="Mostrar Todos", command=self.show_contacts).pack(side=tk.LEFT, padx=5)
        
        # Lista de contactos
        list_frame = ttk.LabelFrame(main_frame, text="Lista de Contactos", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Scrollbar para la lista
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview para mostrar contactos
        self.contact_tree = ttk.Treeview(list_frame, columns=("Teléfono", "Correo", "Dirección", "Búsquedas"), 
                                       show="headings", selectmode="browse")
        self.contact_tree.pack(fill=tk.BOTH, expand=True)
        
        # Configurar scrollbar
        scrollbar.config(command=self.contact_tree.yview)
        self.contact_tree.config(yscrollcommand=scrollbar.set)
        
        # Configurar columnas
        self.contact_tree.heading("Teléfono", text="Teléfono")
        self.contact_tree.heading("Correo", text="Correo")
        self.contact_tree.heading("Dirección", text="Dirección")
        self.contact_tree.heading("Búsquedas", text="Búsquedas")
        
        # Ajustar ancho de columnas
        for col in ("Teléfono", "Correo", "Dirección", "Búsquedas"):
            self.contact_tree.column(col, width=100)
    
    def create_form_field(self, parent, label_text, row):
        ttk.Label(parent, text=label_text).grid(row=row, column=0, padx=5, pady=2, sticky=tk.W)
        entry = ttk.Entry(parent, width=40)
        entry.grid(row=row, column=1, padx=5, pady=2, sticky=tk.W)
        return entry
    
    def add_contact(self):
        # Obtener valores de los campos
        name = self.name_entry.get()
        phone = self.phone_entry.get()
        email = self.email_entry.get()
        
        if name and phone and email:
            response = messagebox.askyesno("Dirección", "¿Desea agregar una dirección?")
            if response:
                self.show_address_dialog(name, phone, email)
            else:
                self.save_contact(name, phone, email, "No especificada")
        else:
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
    
    def show_address_dialog(self, name, phone, email):
        dialog = tk.Toplevel(self.root)
        dialog.title("Agregar Dirección")
        dialog.geometry("400x150")
        dialog.transient(self.root)
        
        ttk.Label(dialog, text="Dirección:").pack(padx=20, pady=10)
        address_entry = ttk.Entry(dialog, width=50)
        address_entry.pack(padx=20)
        
        def save():
            address = address_entry.get()
            self.save_contact(name, phone, email, address if address else "No especificada")
            dialog.destroy()
        
        ttk.Button(dialog, text="Guardar", command=save).pack(pady=20)
    
    def save_contact(self, name, phone, email, address):
        contacts.append({
            'Nombre': name,
            'Teléfono': phone,
            'Correo': email,
            'Dirección': address,
            'Veces buscado': 0
        })
        self.clear_form()
        self.show_contacts()
        messagebox.showinfo("Éxito", "Contacto agregado correctamente")
    
    def clear_form(self):
        for entry in (self.name_entry, self.phone_entry, self.email_entry):
            entry.delete(0, tk.END)
    
    def show_contacts(self):
        # Limpiar lista actual
        for item in self.contact_tree.get_children():
            self.contact_tree.delete(item)
        
        # Ordenar contactos por número de búsquedas
        sorted_contacts = sorted(contacts, key=lambda x: x['Veces buscado'], reverse=True)
        
        # Insertar contactos en el treeview
        for contact in sorted_contacts:
            values = (
                contact['Teléfono'],
                contact['Correo'],
                contact['Dirección'],
                f"{contact['Veces buscado']} veces"
            )
            self.contact_tree.insert('', tk.END, text=contact['Nombre'], values=values)
    
    def search_contact(self):
        search_term = self.search_entry.get().lower()
        if not search_term:
            messagebox.showinfo("Error", "Ingrese un nombre para buscar")
            return
        
        found = False
        for contact in contacts:
            if contact['Nombre'].lower() == search_term:
                contact['Veces buscado'] += 1
                found = True
        
        if found:
            self.show_contacts()
        else:
            messagebox.showinfo("Resultado", "Contacto no encontrado")

if __name__ == "__main__":
    root = tk.Tk()
    app = ContactApp(root)
    root.mainloop()