# Run python -m Frontend.gui
import customtkinter as ctk
import tkinter as tk



from Interpreter import parser
from Interpreter.tokenizer import tokenize, tokens
from Interpreter.evaluator import evaluate_program, global_environment, set_runtime, InputRequest
from Interpreter.runtime import RunTimeIO

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Dinky IDE")
        self.geometry("1100x700")
        self.iconbitmap("Assets/dinky.ico")
        self.minsize(800,600)

        self.menu_bar = MenuBar(self)
        self.config(menu=self.menu_bar)


        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        

        self.run_button = ctk.CTkButton(self, text="Run", command=self.run_code)
        self.run_button.grid(row=0, column=0, sticky="w", padx=10, pady=10)

        self.code_editor = CodeEditor(self)
        self.code_editor.grid(row=1, column=0, sticky="nsew", padx=(10, 0), pady=10)

        self.scrollbar = ctk.CTkScrollbar(self, command=self.code_editor.yview)
        self.scrollbar.grid(row=1, column=1, sticky="ns", pady=10)

        self.code_editor.configure(yscrollcommand=self.scrollbar.set)

        self.console = Console(self)
        self.console.grid(row=2, column=0, sticky="nsew", padx=(10, 0), pady=10)

        self.input_entry = InputEntry(self)
        self.input_entry.grid(row=3, column=0, sticky="ew", padx=(10, 0), pady=(0, 10))

        self.current_file = None
        self.runtime_io = RunTimeIO(self.console.accept_input, self.console.write)
        set_runtime(self.runtime_io)

        self.execution = None

    def run_code(self):
        code = self.code_editor.get("1.0", tk.END).strip()

        #print("Running code:")
        #print(code)

        tokenize(code)

        root = parser.parse_program(tokens)
        
        self.execution = evaluate_program(root, global_environment)
        self.advance_execution()

    def advance_execution(self):
        try:
            request = next(self.execution)
            if isinstance(request, InputRequest):
                self.input_entry.set_state("normal")
                self.input_entry.focus()

        except StopIteration:
            self.execution = None
            self.input_entry.set_state("disabled")
            self.console.write("\nExecution finished.\n")


class MenuBar(tk.Menu):
    def __init__(self, master):
        super().__init__(master)
        self.master = master

        file_menu = tk.Menu(self, tearoff=0)
        self.add_cascade(label="File", menu=file_menu)

        file_menu.add_command(label="New File", command=self.new_file)
        file_menu.add_command(label="Open File", command=self.open_file)
        file_menu.add_command(label="Save File", command=self.save_file)
        file_menu.add_command(label="Save As", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.master.quit)

        edit_menu = tk.Menu(self, tearoff=0)
        self.add_cascade(label="Edit", menu=edit_menu)

        edit_menu.add_command(label="Cut")
        edit_menu.add_command(label="Copy")
        edit_menu.add_command(label="Paste")

    def open_file(self):
        file_path = tk.filedialog.askopenfilename(filetypes=[("Dinky Files", "*.dinky"), ("All Files", "*.*")])
        if file_path:
            with open(file_path, "r") as file:
                code = file.read()
                self.master.code_editor.delete("1.0", tk.END)
                self.master.code_editor.insert(tk.END, code)
                self.master.current_file = file_path
                print(f"File opened: {file_path}")

    def save_file(self):
        if self.master.current_file is None:
            self.save_as_file()
            return

        with open(self.master.current_file, "w") as file:
            code = self.master.code_editor.get("1.0", tk.END)
            file.write(code)
            print(f"File saved: {self.master.current_file}")

    def save_as_file(self):
        file_path = tk.filedialog.asksaveasfilename(defaultextension=".dinky", filetypes=[("Dinky Files", "*.dinky"), ("All Files", "*.*")])
        if file_path:
            with open(file_path, "w") as file:
                code = self.master.code_editor.get("1.0", tk.END)
                file.write(code)
                self.master.current_file = file_path
                print(f"File saved as: {file_path}")

    def new_file(self):
        self.master.code_editor.delete("1.0", tk.END)
        self.master.current_file = None
        print("New file created.")
        
        
class CodeEditor(ctk.CTkTextbox):
    def __init__(self, master):
        super().__init__(master, activate_scrollbars=False)
        self.master = master

        self.configure(font=("Courier New", 12), wrap="none")


class Console(ctk.CTkTextbox):
    def __init__(self, master):
        super().__init__(master, activate_scrollbars=False)
        self.master = master

        self.configure(font=("Courier New", 12), wrap="none", state="disabled")

    def write(self, text):
        self.configure(state="normal")
        self.insert(tk.END, text)
        self.configure(state="disabled")
        self.see(tk.END)

    def accept_input(self, prompt=""):
        self.configure(state="normal")
        self.insert(tk.END, prompt)
        self.configure(state="disabled")
        self.see(tk.END)

class InputEntry(ctk.CTkEntry):
    def __init__(self, master):
        super().__init__(master)
        self.master = master

        self.bind("<Return>", self.read)

    def read(self, event):
        if self.master.execution is None:
            return

        input_text = self.get()

        self.master.console.write(input_text + "\n")
        self.delete(0, tk.END)
        self.configure(state="disabled")

        try:
            request = self.master.execution.send(input_text)
            if isinstance(request, InputRequest):
                self.configure(state="normal")
                self.focus()
        except StopIteration:
            self.master.execution = None
            self.configure(state="disabled")
            self.master.console.write("\nExecution finished.\n")

    def set_state(self, state):
        self.configure(state=state)
        

def main():
    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()