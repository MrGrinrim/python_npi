import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import sqlite3

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Библиотека")
        self.root.geometry("800x600")
        
        self.create_database()
        self.create_widgets()
        self.load_books()

    def create_database(self):
        self.conn = sqlite3.connect('library.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                file_path TEXT NOT NULL
            )
        ''')
        self.conn.commit()

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        search_frame = ttk.Frame(main_frame)
        search_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(search_frame, text="Поиск:").grid(row=0, column=0, padx=5)
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=40)
        self.search_entry.grid(row=0, column=1, padx=5)
        self.search_entry.bind('<KeyRelease>', self.search_books)
        
        ttk.Button(search_frame, text="Добавить книгу", command=self.add_book).grid(row=0, column=2, padx=5)
        
        columns = ('title', 'author')
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=20)
        self.tree.heading('title', text='Название')
        self.tree.heading('author', text='Автор')
        self.tree.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        self.tree.bind('<Double-1>', self.open_book)
        
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=1, column=2, sticky=(tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)

    def load_books(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        self.cursor.execute("SELECT title, author FROM books")
        for row in self.cursor.fetchall():
            self.tree.insert('', tk.END, values=row)

    def search_books(self, event):
        query = self.search_var.get().lower()
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        self.cursor.execute("SELECT title, author FROM books")
        for row in self.cursor.fetchall():
            if query in row[0].lower() or query in row[1].lower():
                self.tree.insert('', tk.END, values=row)

    def add_book(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Книги", "*.epub *.fb2 *.pdf"), ("Все файлы", "*.*")]
        )
        
        if file_path:
            title = os.path.basename(file_path)
            author = "Неизвестный автор"
            
            self.cursor.execute("INSERT INTO books (title, author, file_path) VALUES (?, ?, ?)",
                              (title, author, file_path))
            self.conn.commit()
            self.load_books()
            messagebox.showinfo("Успех", "Книга добавлена в библиотеку")

    def open_book(self, event):
        selected_item = self.tree.selection()
        if selected_item:
            item = self.tree.item(selected_item[0])
            title = item['values'][0]
            
            self.cursor.execute("SELECT file_path FROM books WHERE title=?", (title,))
            result = self.cursor.fetchone()
            
            if result:
                file_path = result[0]
                try:
                    os.startfile(file_path)
                except:
                    messagebox.showerror("Ошибка", "Не удалось открыть файл")

def main():
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()