import tkinter as tk
from tkinter import ttk, messagebox

class ContactBookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book")
        self.root.geometry("600x500")

        self.contacts = []

       
        self.create_widgets()
        self.load_sample_contacts()

    def load_sample_contacts(self):
        
        sample_contacts = [
            {"name": "Iron Man", "phone": "1234567890", "email": "tonystark@gmail.com", "address": "Stark Tower, New York"},
            {"name": "Thor", "phone": "7846382098", "email": "odinputra@gmail.com", "address": "Asgard"}
        ]
        self.contacts.extend(sample_contacts)
        self.update_contact_list()

    def create_widgets(self):
        
        self.left_frame = ttk.Frame(self.root)
        self.left_frame.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.BOTH, expand=True)

        self.right_frame = ttk.Frame(self.root)
        self.right_frame.pack(side=tk.RIGHT, padx=10, pady=10, fill=tk.BOTH, expand=True)

        
        ttk.Label(self.left_frame, text="Contact List").pack(anchor=tk.W)

        self.contact_tree = ttk.Treeview(self.left_frame, columns=("Name", "Phone"), show="headings")
        self.contact_tree.heading("Name", text="Name")
        self.contact_tree.heading("Phone", text="Phone")
        self.contact_tree.column("Name", width=150)
        self.contact_tree.column("Phone", width=100)
        self.contact_tree.pack(fill=tk.BOTH, expand=True)

        self.contact_tree.bind("<<TreeviewSelect>>", self.show_contact_details)

        
        self.search_frame = ttk.Frame(self.left_frame)
        self.search_frame.pack(fill=tk.X, pady=5)

        self.search_entry = ttk.Entry(self.search_frame)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        self.search_button = ttk.Button(self.search_frame, text="Search", command=self.search_contacts)
        self.search_button.pack(side=tk.LEFT)

        
        ttk.Label(self.right_frame, text="Contact Details").pack(anchor=tk.W)

        self.detail_frame = ttk.Frame(self.right_frame)
        self.detail_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(self.detail_frame, text="Name:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.name_var = tk.StringVar()
        self.name_entry = ttk.Entry(self.detail_frame, textvariable=self.name_var)
        self.name_entry.grid(row=0, column=1, sticky=tk.EW, pady=2, padx=5)

        ttk.Label(self.detail_frame, text="Phone:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.phone_var = tk.StringVar()
        self.phone_entry = ttk.Entry(self.detail_frame, textvariable=self.phone_var)
        self.phone_entry.grid(row=1, column=1, sticky=tk.EW, pady=2, padx=5)

        ttk.Label(self.detail_frame, text="Email:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.email_var = tk.StringVar()
        self.email_entry = ttk.Entry(self.detail_frame, textvariable=self.email_var)
        self.email_entry.grid(row=2, column=1, sticky=tk.EW, pady=2, padx=5)

        ttk.Label(self.detail_frame, text="Address:").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.address_var = tk.StringVar()
        self.address_entry = ttk.Entry(self.detail_frame, textvariable=self.address_var)
        self.address_entry.grid(row=3, column=1, sticky=tk.EW, pady=2, padx=5)

        
        self.button_frame = ttk.Frame(self.right_frame)
        self.button_frame.pack(fill=tk.X, pady=10)

        self.add_button = ttk.Button(self.button_frame, text="Add", command=self.add_contact)
        self.add_button.pack(side=tk.LEFT, padx=5)

        self.update_button = ttk.Button(self.button_frame, text="Update", command=self.update_contact)
        self.update_button.pack(side=tk.LEFT, padx=5)

        self.delete_button = ttk.Button(self.button_frame, text="Delete", command=self.delete_contact)
        self.delete_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = ttk.Button(self.button_frame, text="Clear", command=self.clear_fields)
        self.clear_button.pack(side=tk.LEFT, padx=5)

    def update_contact_list(self):
        self.contact_tree.delete(*self.contact_tree.get_children())
        for contact in self.contacts:
            self.contact_tree.insert("", tk.END, values=(contact["name"], contact["phone"]))

    def show_contact_details(self, event):
        selected_item = self.contact_tree.selection()
        if selected_item:
            item = self.contact_tree.item(selected_item)
            name = item["values"][0]
            for contact in self.contacts:
                if contact["name"] == name:
                    self.name_var.set(contact["name"])
                    self.phone_var.set(contact["phone"])
                    self.email_var.set(contact["email"])
                    self.address_var.set(contact["address"])
                    break

    def search_contacts(self):
        search_term = self.search_entry.get().lower()
        if not search_term:
            self.update_contact_list()
            return

        matching_contacts = []
        for contact in self.contacts:
            if (search_term in contact["name"].lower()) or (search_term in contact["phone"]):
                matching_contacts.append(contact)

        self.contact_tree.delete(*self.contact_tree.get_children())
        for contact in matching_contacts:
            self.contact_tree.insert("", tk.END, values=(contact["name"], contact["phone"]))

    def add_contact(self):
        name = self.name_var.get()
        phone = self.phone_var.get()
        email = self.email_var.get()
        address = self.address_var.get()

        if not name or not phone:
            messagebox.showwarning("Warning", "Name and Phone are required!")
            return

        new_contact = {
            "name": name,
            "phone": phone,
            "email": email if email else "N/A",
            "address": address if address else "N/A"
        }

        self.contacts.append(new_contact)
        self.update_contact_list()
        self.clear_fields()
        messagebox.showinfo("Success", "Contact added successfully!")

    def update_contact(self):
        selected_item = self.contact_tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a contact to update!")
            return

        name = self.name_var.get()
        phone = self.phone_var.get()
        email = self.email_var.get()
        address = self.address_var.get()

        if not name or not phone:
            messagebox.showwarning("Warning", "Name and Phone are required!")
            return

        item = self.contact_tree.item(selected_item)
        old_name = item["values"][0]

        for contact in self.contacts:
            if contact["name"] == old_name:
                contact["name"] = name
                contact["phone"] = phone
                contact["email"] = email if email else "N/A"
                contact["address"] = address if address else "N/A"
                break

        self.update_contact_list()
        messagebox.showinfo("Success", "Contact updated successfully!")

    def delete_contact(self):
        selected_item = self.contact_tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a contact to delete!")
            return

        item = self.contact_tree.item(selected_item)
        name = item["values"][0]

        for i, contact in enumerate(self.contacts):
            if contact["name"] == name:
                del self.contacts[i]
                break

        self.update_contact_list()
        self.clear_fields()
        messagebox.showinfo("Success", "Contact deleted successfully!")

    def clear_fields(self):
        self.name_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.address_var.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBookApp(root)
    root.mainloop()