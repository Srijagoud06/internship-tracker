import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# DATABASE CONNECTION
def connect_db():
    return sqlite3.connect("internships.db")


# MAIN WINDOW
root = tk.Tk()
root.title("Internship Tracker")
root.geometry("800x650")
root.configure(bg="#101820")


# TITLE
tk.Label(
    root,
    text="INTERNSHIP TRACKER",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#101820"
).pack(pady=25)


tk.Label(root, text="Company Name",
         bg="#101820", fg="white").pack()

company_entry = tk.Entry(root, width=40)
company_entry.pack(pady=5)


tk.Label(root, text="Job Role",
         bg="#101820", fg="white").pack()

role_entry = tk.Entry(root, width=40)
role_entry.pack(pady=5)


tk.Label(root, text="Application Deadline",
         bg="#101820", fg="white").pack()

deadline_entry = tk.Entry(root, width=40)
deadline_entry.pack(pady=5)


tk.Label(root, text="Application Status",
         bg="#101820", fg="white").pack()

status_var = tk.StringVar(value="Not Applied")

tk.OptionMenu(
    root,
    status_var,
    "Not Applied",
    "Applied",
    "Interview",
    "Rejected",
    "Selected"
).pack(pady=5)


# ADD INTERNSHIP
def add_internship():
    company = company_entry.get().strip()
    role = role_entry.get().strip()
    deadline = deadline_entry.get().strip()
    status = status_var.get()

    if not company or not role:
        messagebox.showwarning(
            "Missing Details",
            "Please enter company and role."
        )
        return

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO internships
        (company, role, deadline, status)
        VALUES (?, ?, ?, ?)""",
        (company, role, deadline, status)
    )

    connection.commit()
    connection.close()

    messagebox.showinfo(
        "Success",
        "Internship saved successfully!"
    )

    company_entry.delete(0, tk.END)
    role_entry.delete(0, tk.END)
    deadline_entry.delete(0, tk.END)


# VIEW APPLICATIONS
def view_applications():
    dashboard = tk.Toplevel(root)
    dashboard.title("My Applications")
    dashboard.geometry("850x450")

    table = ttk.Treeview(
        dashboard,
        columns=("ID", "Company", "Role", "Deadline", "Status"),
        show="headings"
    )

    for column in ("ID", "Company", "Role", "Deadline", "Status"):
        table.heading(column, text=column)

    table.column("ID", width=40)
    table.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_table():
        for item in table.get_children():
            table.delete(item)

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id, company, role, deadline, status "
            "FROM internships"
        )

        for record in cursor.fetchall():
            table.insert("", "end", values=record)

        connection.close()

    refresh_table()

    # DELETE APPLICATION
    def delete_application():
        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection",
                "Select an application first."
            )
            return

        values = table.item(selected[0], "values")
        app_id = values[0]

        if not messagebox.askyesno(
            "Confirm",
            "Delete this application?"
        ):
            return

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM internships WHERE id=?",
            (app_id,)
        )

        connection.commit()
        connection.close()

        refresh_table()

        messagebox.showinfo(
            "Deleted",
            "Application deleted."
        )

    # UPDATE STATUS
    def update_status():
        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection",
                "Select an application first."
            )
            return

        app_id = table.item(
            selected[0], "values"
        )[0]

        new_status = tk.StringVar(value="Applied")

        status_window = tk.Toplevel(dashboard)
        status_window.title("Update Status")
        status_window.geometry("250x180")

        tk.Label(
            status_window,
            text="Choose new status"
        ).pack(pady=10)

        ttk.Combobox(
            status_window,
            textvariable=new_status,
            values=[
                "Not Applied",
                "Applied",
                "Interview",
                "Rejected",
                "Selected"
            ],
            state="readonly"
        ).pack(pady=10)

        def save_status():
            connection = connect_db()
            cursor = connection.cursor()

            cursor.execute(
                "UPDATE internships SET status=? WHERE id=?",
                (new_status.get(), app_id)
            )

            connection.commit()
            connection.close()

            refresh_table()
            status_window.destroy()

            messagebox.showinfo(
                "Updated",
                "Status updated successfully."
            )

        tk.Button(
            status_window,
            text="Save Status",
            command=save_status
        ).pack(pady=10)

    tk.Button(
        dashboard,
        text="Delete Application",
        command=delete_application,
        bg="#FF6B6B"
    ).pack(pady=5)

    tk.Button(
        dashboard,
        text="Update Status",
        command=update_status,
        bg="#FFD166"
    ).pack(pady=5)


# MAIN BUTTONS
tk.Button(
    root,
    text="Add Internship",
    command=add_internship,
    bg="#00D4FF",
    font=("Arial", 12, "bold")
).pack(pady=20)

tk.Button(
    root,
    text="View Applications",
    command=view_applications,
    bg="#FFD166",
    font=("Arial", 12, "bold")
).pack(pady=10)


root.mainloop()