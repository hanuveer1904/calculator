import tkinter as tk

class Calculator:
    def __init__(self, master):
        self.master = master
        self.master.title("Calculator")
        self.master.geometry("350x450")
        self.master.configure(bg="#2E2E2E")  # Set background color
        
        self.expression = ""
        self.result_var = tk.StringVar()
        
        self.create_widgets()
        
    def create_widgets(self):
        # Display
        self.display = tk.Entry(
            self.master, 
            textvariable=self.result_var, 
            font=("Arial", 24), 
            bd=10, 
            insertwidth=4, 
            width=14, 
            borderwidth=4, 
            bg="#000", 
            fg="#FFF", 
            justify="right"
        )
        self.display.grid(row=0, column=0, columnspan=4, pady=10)
        
        # Button layout and styling
        buttons = [
            '7', '8', '9', '/', 
            '4', '5', '6', '*', 
            '1', '2', '3', '-', 
            '0', 'C', '=', '+'
        ]
        
        colors = {
            "numbers": "#4CAF50",
            "operators": "#FF9800",
            "special": "#F44336"
        }
        
        row_val = 1
        col_val = 0
        
        for button in buttons:
            if button.isdigit():
                bg_color = colors["numbers"]
            elif button in ['/', '*', '-', '+']:
                bg_color = colors["operators"]
            else:
                bg_color = colors["special"]
            
            btn = tk.Button(
                self.master,
                text=button,
                padx=20,
                pady=20,
                font=("Arial", 18),
                bg=bg_color,
                fg="white",
                activebackground="white",
                activeforeground="black",
                borderwidth=0,
                command=lambda b=button: self.on_button_click(b)
            )
            btn.grid(row=row_val, column=col_val, padx=5, pady=5)
            
            # Add animations (hover effects)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="white", fg=bg_color))
            btn.bind("<Leave>", lambda e, b=btn, c=bg_color: b.config(bg=c, fg="white"))
            
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1
                
    def on_button_click(self, button):
        if button == 'C':
            self.expression = ""
            self.result_var.set("")
        elif button == '=':
            try:
                self.expression = str(eval(self.expression))
                self.result_var.set(self.expression)
            except Exception as e:
                self.result_var.set("Error")
                self.expression = ""
        else:
            self.expression += button
            self.result_var.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()
