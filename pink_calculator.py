#!/usr/bin/env python3
"""
Simple Pink Calculator - macOS compatible
"""

import tkinter as tk
import sys

class PinkCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Pink Calculator")
        self.root.geometry("350x550")
        self.root.resizable(False, False)
        
        # macOS specific fixes
        if sys.platform == "darwin":
            try:
                from tkinter import ttk
                style = ttk.Style()
                style.theme_use('clam')
            except:
                pass
        
        # Force background colors
        self.root.configure(bg="#FFC0CB")
        
        # Current expression
        self.current = ""
        
        # Display
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        # Display frame with explicit background
        display_frame = tk.Frame(root, bg="#FF69B4")
        display_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        self.display = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=("Arial", 40, "bold"),
            bg="#FF69B4",
            fg="white",
            anchor="e",
            padx=20,
            pady=30
        )
        self.display.pack(fill=tk.BOTH, expand=True)
        
        # Button frame
        button_frame = tk.Frame(root, bg="#FFC0CB")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Buttons
        buttons = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]
        
        # Color scheme
        colors = {
            'bg': '#FFC0CB',  # Light pink background
            'number': '#FFFFFF',  # White for numbers
            'number_text': '#FF1493',  # Deep pink text
            'op': '#FF69B4',  # Hot pink for operators
            'op_text': '#FFFFFF',  # White text for operators
            'special': '#FF1493',  # Deep pink for special buttons
            'special_text': '#FFFFFF',  # White text for special
        }
        
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                # Determine button color
                if btn_text in ['C', '±', '%', '=']:
                    bg_color = colors['special']
                    fg_color = colors['special_text']
                elif btn_text in ['÷', '×', '-', '+']:
                    bg_color = colors['op']
                    fg_color = colors['op_text']
                else:
                    bg_color = colors['number']
                    fg_color = colors['number_text']
                
                if btn_text == '0':
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 24, "bold"),
                        bg=bg_color,
                        fg=fg_color,
                        relief="flat",
                        cursor="hand2",
                        command=lambda t=btn_text: self.click(t)
                    )
                    btn.grid(row=i, column=0, columnspan=2, sticky="nsew", padx=2, pady=2)
                else:
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("Arial", 24, "bold"),
                        bg=bg_color,
                        fg=fg_color,
                        relief="flat",
                        cursor="hand2",
                        command=lambda t=btn_text: self.click(t)
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        # Grid weights
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            button_frame.grid_columnconfigure(j, weight=1)
    
    def click(self, btn):
        if btn == 'C':
            self.current = ""
            self.display_var.set("0")
        elif btn == '=':
            if self.current:
                try:
                    expr = self.current.replace('×', '*').replace('÷', '/')
                    result = eval(expr)
                    self.current = str(result)
                    self.display_var.set(self.current)
                except:
                    self.display_var.set("Error")
                    self.current = ""
        elif btn == '±':
            if self.current and self.current != "0":
                if self.current[0] == '-':
                    self.current = self.current[1:]
                else:
                    self.current = '-' + self.current
                self.display_var.set(self.current)
        elif btn == '%':
            if self.current:
                try:
                    self.current = str(float(self.current) / 100)
                    self.display_var.set(self.current)
                except:
                    pass
        else:
            if btn in ['÷', '×', '-', '+']:
                if self.current and self.current[-1] not in ['÷', '×', '-', '+']:
                    self.current += btn
                    self.display_var.set(self.current)
            else:
                if self.current == "0" and btn != '.':
                    self.current = btn
                else:
                    self.current += btn
                self.display_var.set(self.current)

if __name__ == "__main__":
    root = tk.Tk()
    app = PinkCalculator(root)
    root.mainloop()
