from tkinter import *
from tkinter import ttk, messagebox
import json
import os

# ==========================================
# Contact Book Application
# ==========================================

class ContactBook:

    def __init__(self, root):

        self.root = root
        self.root.title("Contact Book")
        self.root.geometry("1000x600")
        self.root.config(bg="#0f172a")
        self.root.resizable(False, False)

        self.contacts = []

        # Load saved contacts
        self.load_contacts()

        # ==================================
        # Title
        # ==================================

        title = Label(
            root,
            text="CONTACT BOOK",
            font=("Segoe UI", 28, "bold"),
            bg="#0f172a",
            fg="white"
        )

        title.pack(pady=15)

        # ==================================
        # Main Frame
        # ==================================

        main_frame = Frame(root, bg="#0f172a")
        main_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

        # ==================================
        # Left Frame (Form)
        # ==================================

        left_frame = Frame(
            main_frame,
            bg="#111827",
            bd=0
        )

        left_frame.pack(side=LEFT, fill=Y, padx=10)

        form_title = Label(
            left_frame,
            text="Contact Details",
            font=("Segoe UI", 18, "bold"),
            bg="#111827",
            fg="white"
        )

        form_title.pack(pady=15)

        # ===============================
        # Input Fields
        # ===============================

        self.name_var = StringVar()
        self.phone_var = StringVar()
        self.email_var = StringVar()
        self.address_var = StringVar()
        self.search_var = StringVar()

        self.create_label_entry(left_frame, "Full Name", self.name_var)
        self.create_label_entry(left_frame, "Phone Number", self.phone_var)
        self.create_label_entry(left_frame, "Email Address", self.email_var)
        self.create_label_entry(left_frame, "Address", self.address_var)

        # ===============================
        # Buttons
        # ===============================

        btn_frame = Frame(left_frame, bg="#111827")
        btn_frame.pack(pady=20)

        self.create_button(
            btn_frame,
            "Add Contact",
            self.add_contact,
            "#22c55e"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.create_button(
            btn_frame,
            "Update",
            self.update_contact,
            "#3b82f6"
        ).grid(row=0, column=1, padx=5, pady=5)

        self.create_button(
            btn_frame,
            "Delete",
            self.delete_contact,
            "#ef4444"
        ).grid(row=1, column=0, padx=5, pady=5)

        self.create_button(
            btn_frame,
            "Clear",
            self.clear_fields,
            "#f59e0b"
        ).grid(row=1, column=1, padx=5, pady=5)

        # ==================================
        # Right Frame (Table)
        # ==================================

        right_frame = Frame(main_frame, bg="#0f172a")
        right_frame.pack(side=RIGHT, fill=BOTH, expand=True)

        # Search Bar
        search_frame = Frame(right_frame, bg="#0f172a")
        search_frame.pack(fill=X, pady=10)

        search_entry = Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Segoe UI", 14),
            width=30
        )

        search_entry.pack(side=LEFT, padx=10)

        self.create_button(
            search_frame,
            "Search",
            self.search_contact,
            "#8b5cf6"
        ).pack(side=LEFT, padx=5)

        self.create_button(
            search_frame,
            "Show All",
            self.display_contacts,
            "#06b6d4"
        ).pack(side=LEFT, padx=5)

        # ==================================
        # Table
        # ==================================

        columns = ("Name", "Phone", "Email", "Address")

        self.contact_table = ttk.Treeview(
            right_frame,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:
            self.contact_table.heading(col, text=col)
            self.contact_table.column(col, width=150)

        self.contact_table.pack(fill=BOTH, expand=True)

        # Scrollbar
        scrollbar = Scrollbar(
            self.contact_table,
            orient=VERTICAL,
            command=self.contact_table.yview
        )

        self.contact_table.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=RIGHT, fill=Y)

        # Row Selection
        self.contact_table.bind(
            "<<TreeviewSelect>>",
            self.select_contact
        )

        self.display_contacts()

    # ==========================================
    # Create Input Field
    # ==========================================

    def create_label_entry(self, parent, text, variable):

        label = Label(
            parent,
            text=text,
            font=("Segoe UI", 12, "bold"),
            bg="#111827",
            fg="white"
        )

        label.pack(anchor="w", padx=20, pady=(10, 2))

        entry = Entry(
            parent,
            textvariable=variable,
            font=("Segoe UI", 12),
            width=30
        )

        entry.pack(padx=20, pady=5, ipady=5)

    # ==========================================
    # Create Buttons
    # ==========================================

    def create_button(self, parent, text, command, color):

        return Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            relief=FLAT,
            cursor="hand2",
            padx=15,
            pady=8
        )

    # ==========================================
    # Add Contact
    # ==========================================

    def add_contact(self):

        name = self.name_var.get().strip()
        phone = self.phone_var.get().strip()
        email = self.email_var.get().strip()
        address = self.address_var.get().strip()

        # Validation
        if not name or not phone or not email or not address:

            messagebox.showerror(
                "Error",
                "All fields are required!"
            )

            return

        if not phone.isdigit() or len(phone) != 10:

            messagebox.showerror(
                "Error",
                "Phone number must contain 10 digits!"
            )

            return

        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

        self.contacts.append(contact)

        self.save_contacts()

        self.display_contacts()

        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Contact Added Successfully!"
        )

    # ==========================================
    # Display Contacts
    # ==========================================

    def display_contacts(self):

        self.contact_table.delete(
            *self.contact_table.get_children()
        )

        for contact in self.contacts:

            self.contact_table.insert(
                "",
                END,
                values=(
                    contact["name"],
                    contact["phone"],
                    contact["email"],
                    contact["address"]
                )
            )

    # ==========================================
    # Select Contact
    # ==========================================

    def select_contact(self, event):

        selected = self.contact_table.focus()

        values = self.contact_table.item(selected, "values")

        if values:

            self.name_var.set(values[0])
            self.phone_var.set(values[1])
            self.email_var.set(values[2])
            self.address_var.set(values[3])

    # ==========================================
    # Update Contact
    # ==========================================

    def update_contact(self):

        selected = self.contact_table.focus()

        if not selected:

            messagebox.showerror(
                "Error",
                "Please select a contact!"
            )

            return

        index = self.contact_table.index(selected)

        self.contacts[index] = {
            "name": self.name_var.get(),
            "phone": self.phone_var.get(),
            "email": self.email_var.get(),
            "address": self.address_var.get()
        }

        self.save_contacts()

        self.display_contacts()

        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Contact Updated Successfully!"
        )

    # ==========================================
    # Delete Contact
    # ==========================================

    def delete_contact(self):

        selected = self.contact_table.focus()

        if not selected:

            messagebox.showerror(
                "Error",
                "Please select a contact!"
            )

            return

        confirm = messagebox.askyesno(
            "Delete",
            "Are you sure you want to delete?"
        )

        if confirm:

            index = self.contact_table.index(selected)

            del self.contacts[index]

            self.save_contacts()

            self.display_contacts()

            self.clear_fields()

            messagebox.showinfo(
                "Deleted",
                "Contact Deleted Successfully!"
            )

    # ==========================================
    # Search Contact
    # ==========================================

    def search_contact(self):

        keyword = self.search_var.get().lower()

        self.contact_table.delete(
            *self.contact_table.get_children()
        )

        for contact in self.contacts:

            if (
                keyword in contact["name"].lower()
                or keyword in contact["phone"]
            ):

                self.contact_table.insert(
                    "",
                    END,
                    values=(
                        contact["name"],
                        contact["phone"],
                        contact["email"],
                        contact["address"]
                    )
                )

    # ==========================================
    # Clear Fields
    # ==========================================

    def clear_fields(self):

        self.name_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.address_var.set("")

    # ==========================================
    # Save Contacts
    # ==========================================

    def save_contacts(self):

        with open("contacts.json", "w") as file:

            json.dump(self.contacts, file, indent=4)

    # ==========================================
    # Load Contacts
    # ==========================================

    def load_contacts(self):

        if os.path.exists("contacts.json"):

            with open("contacts.json", "r") as file:

                self.contacts = json.load(file)

# ==========================================
# Main Program
# ==========================================

root = Tk()

app = ContactBook(root)

root.mainloop()