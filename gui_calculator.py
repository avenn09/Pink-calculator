#!/usr/bin/env python3
"""
Pink GUI Calculator
A beautiful pink calculator with buttons using Tkinter
"""

import tkinter as tk
from tkinter import ttk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Pink Calculator")
        self.root.geometry("320x500")
        self.root.resizable(False, False)
        
        # Force light theme
        try:
            style = ttk.Style()
            style.theme_use('clam')
        except:
            pass
        
        self.root.configure(bg="pink")
        
        # Current expression
        self.current = ""
        
        # Display
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        # Create display
        self.display = tk.Label(
            root, 
            textvariable=self.display_var,
            font=("Arial", 36, "bold"),
            bg="hotpink",
            fg="white",
            anchor="e",
            padx=20,
            pady=25,
            relief="raised",
            bd=5
        )
        self.display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button frame
        button_frame = tk.Frame(root, bg="pink")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button layout
        buttons = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]
        
        # Button colors (pink theme)
        btn_colors = {
            'C': 'deeppink',
            '±': 'deeppink',
            '%': 'deeppink',
            '÷': 'hotpink',
            '×': 'hotpink',
            '-': 'hotpink',
            '+': 'hotpink',
            '=': 'deeppink',
            '0': 'white',
            '.': 'white',
        }
        
        # Create buttons
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                if btn_text == '0':
                    # Zero button spans two columns
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 20, "bold"),
                        bg=btn_colors.get(btn_text, 'white'),
                        fg="deeppink" if btn_text in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '.'] else "white",
                        relief="raised",
                        bd=4,
                        cursor="hand2",
                        activebackground="lightpink",
                        command=lambda t=btn_text: self.button_click(t)
                    )
                    btn.grid(row=i, column=0, columnspan=2, sticky="nsew", padx=3, pady=3)
                else:
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 20, "bold"),
                        bg=btn_colors.get(btn_text, 'white'),
                        fg="deeppink" if btn_text in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '.'] else "white",
                        relief="raised",
                        bd=4,
                        cursor="hand2",
                        activebackground="lightpink",
                        command=lambda t=btn_text: self.button_click(t)
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=3, pady=3)
        
        # Configure grid weights
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            button_frame.grid_columnconfigure(j, weight=1)
    
    def button_click(self, btn_text):
        if btn_text == 'C':
            self.current = ""
            self.display_var.set("0")
        elif btn_text == '±':
            if self.current and self.current != "0":
                if self.current[0] == '-':
                    self.current = self.current[1:]
                else:
                    self.current = '-' + self.current
                self.display_var.set(self.current)
        elif btn_text == '%':
            if self.current:
                try:
                    self.current = str(float(self.current) / 100)
                    self.display_var.set(self.current)
                except:
                    self.display_var.set("Error")
                    self.current = ""
        elif btn_text == '=':
            if self.current:
                try:
                    # Replace display symbols with Python operators
                    expression = self.current.replace('×', '*').replace('÷', '/')
                    result = eval(expression)
                    # Format result to avoid long decimals
                    if result == int(result):
                        self.current = str(int(result))
                    else:
                        self.current = str(result)
                    self.display_var.set(self.current)
                except:
                    self.display_var.set("Error")
                    self.current = ""
        else:
            if btn_text in ['÷', '×', '-', '+']:
                # Operators - only add if there's a current number
                if self.current and self.current[-1] not in ['÷', '×', '-', '+']:
                    self.current += btn_text
                    self.display_var.set(self.current)
            else:
                # Numbers and decimal
                if self.current == "0" and btn_text != '.':
                    self.current = btn_text
                elif btn_text == '.' and '.' in self.current.split('÷')[-1].split('×')[-1].split('-')[-1].split('+')[-1]:
                    # Don't add decimal if already in current number
                    pass
                else:
                    self.current += btn_text
                self.display_var.set(self.current)

def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
