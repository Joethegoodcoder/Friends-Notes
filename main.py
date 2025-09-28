
import tkinter as tk
from tkinter import messagebox, filedialog
import tkinter
import os
from tkinter import *
from tkinter.ttk import *



class NoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Friends Notes")
        self.root.geometry("600x500")
        self.create_menu()
        self.create_header()
        self.create_text_area()
       

    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        large_icon = tk.PhotoImage(file=r"C:\Users\frien\OneDrive\Desktop\FriendsNotes\logo.gif")
        root.iconphoto(False, large_icon)

        # File Menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Open", command=self.open_note)
        file_menu.add_command(label="Save", command=self.save_note)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        # Help Menu
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

    def create_header(self):
        title_frame = tk.Frame(self.root, bg="#f0f0f0")
        title_frame.pack(fill=tk.X, pady=(5, 0))

        title_label = tk.Label(title_frame, text="Friends Notes", font=("Helvetica", 18, "bold"), bg="#f0f0f0")
        title_label.pack(pady=10)

    def create_text_area(self):
        self.text_area = tk.Text(self.root, wrap=tk.WORD, font=("Arial", 12))
        self.text_area.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

    def open_note(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    content = file.read()
                self.text_area.delete("1.0", tk.END)
                self.text_area.insert(tk.END, content)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file:\n{e}")

    def save_note(self):
        content = self.text_area.get("1.0", tk.END).strip()
        if not content:
            messagebox.showwarning("Empty Note", "There's nothing to save!")
            return

        filename = filedialog.asksaveasfilename(defaultextension=".txt",
                                                filetypes=[("Text Files", "*.txt")],
                                                initialfile="Untitled.txt")
        if filename:
            with open(filename, "w", encoding="utf-8") as file:
                file.write(content)
            messagebox.showinfo("Saved", f"Note saved to {filename}")

    def show_about(self):
        messagebox.showinfo("About", "Friends Notes\nA note-taking app made with Python and Tkinter.")

if __name__ == "__main__":
    root = tk.Tk()
    app = NoteApp(root)
    root.mainloop()