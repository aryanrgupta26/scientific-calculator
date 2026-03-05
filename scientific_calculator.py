import tkinter as tk
from tkinter import font
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("500x650")
        self.root.resizable(False, False)
        
        self.expression = ""
        self.result_var = tk.StringVar(value="0")
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface."""
        # Display
        display_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        display_frame.pack(fill="both", padx=5, pady=5)
        
        display = tk.Entry(
            display_frame,
            textvariable=self.result_var,
            font=("Arial", 24, "bold"),
            justify="right",
            bg="#34495e",
            fg="#ecf0f1",
            bd=0
        )
        display.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Main frame for buttons
        button_frame = tk.Frame(self.root, bg="#2c3e50")
        button_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Button layout
        buttons = [
            ["C", "DEL", "π", "e"],
            ["sin", "cos", "tan", "√"],
            ["log", "ln", "x²", "x^y"],
            ["(", ")", "/", "*"],
            ["7", "8", "9", "-"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "="],
            ["0", ".", "±", "1/x"]
        ]
        
        for row in buttons:
            row_frame = tk.Frame(button_frame, bg="#2c3e50")
            row_frame.pack(fill="both", expand=True, padx=2, pady=2)
            
            for btn_text in row:
                self.create_button(row_frame, btn_text)
    
    def create_button(self, parent, text):
        """Create a button with appropriate styling and callback."""
        # Color scheme
        if text == "=":
            bg_color = "#27ae60"  # Green
            fg_color = "white"
            command = self.calculate_result
        elif text in ["C", "DEL"]:
            bg_color = "#e74c3c"  # Red
            fg_color = "white"
            command = lambda: self.clear() if text == "C" else self.delete_last()
        elif text in ["sin", "cos", "tan", "√", "log", "ln", "x²", "x^y", "π", "e", "±", "1/x"]:
            bg_color = "#f39c12"  # Orange
            fg_color = "white"
            command = lambda t=text: self.handle_function(t)
        elif text in ["+", "-", "*", "/", "(", ")"]:
            bg_color = "#3498db"  # Blue
            fg_color = "white"
            command = lambda t=text: self.add_to_expression(t)
        else:  # Numbers and decimal
            bg_color = "#34495e"  # Dark gray
            fg_color = "#ecf0f1"  # Light gray
            command = lambda t=text: self.add_to_expression(t)
        
        button = tk.Button(
            parent,
            text=text,
            bg=bg_color,
            fg=fg_color,
            font=("Arial", 12, "bold"),
            relief="raised",
            bd=1,
            command=command
        )
        button.pack(side="left", fill="both", expand=True, padx=2, pady=2)
    
    def add_to_expression(self, value):
        """Add value to the expression."""
        if value == ".":
            # Prevent multiple decimals in same number
            if "." not in self.expression.split()[-1] if self.expression else True:
                self.expression += value
        else:
            self.expression += str(value)
        
        self.result_var.set(self.expression)
    
    def handle_function(self, func):
        """Handle function buttons."""
        if func == "π":
            self.expression += str(math.pi)
        elif func == "e":
            self.expression += str(math.e)
        elif func == "C":
            self.clear()
            return
        elif func == "sin":
            self.expression += "sin("
        elif func == "cos":
            self.expression += "cos("
        elif func == "tan":
            self.expression += "tan("
        elif func == "√":
            self.expression += "√("
        elif func == "log":
            self.expression += "log("
        elif func == "ln":
            self.expression += "ln("
        elif func == "x²":
            self.expression += "**2"
        elif func == "x^y":
            self.expression += "**"
        elif func == "±":
            # Toggle sign of current number
            try:
                last_num = ""
                for i in range(len(self.expression) - 1, -1, -1):
                    if self.expression[i] in "0123456789.":
                        last_num = self.expression[i] + last_num
                    else:
                        break
                if last_num:
                    self.expression = self.expression[:-len(last_num)] + str(float(last_num) * -1)
            except:
                pass
        elif func == "1/x":
            try:
                result = 1 / float(self.expression)
                self.expression = str(result)
            except:
                pass
        
        self.result_var.set(self.expression)
    
    def clear(self):
        """Clear the expression."""
        self.expression = ""
        self.result_var.set("0")
    
    def delete_last(self):
        """Delete last character."""
        self.expression = self.expression[:-1]
        self.result_var.set(self.expression if self.expression else "0")
    
    def calculate_result(self):
        """Calculate the result of the expression."""
        try:
            # Replace symbols with Python equivalents
            eval_str = self.expression
            eval_str = eval_str.replace("√", "sqrt")
            eval_str = eval_str.replace("sin", "sin")
            eval_str = eval_str.replace("cos", "cos")
            eval_str = eval_str.replace("tan", "tan")
            eval_str = eval_str.replace("log", "log10")
            eval_str = eval_str.replace("ln", "log")
            
            # Create safe math environment
            safe_dict = {
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "sqrt": math.sqrt,
                "log10": math.log10,
                "log": math.log,
                "__builtins__": {}
            }
            
            result = eval(eval_str, safe_dict)
            
            # Round to avoid floating point errors
            if isinstance(result, float):
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
            
            self.expression = str(result)
            self.result_var.set(self.expression)
        except Exception as e:
            self.result_var.set("Error")
            self.expression = ""

if __name__ == "__main__":
    root = tk.Tk()
    calculator = ScientificCalculator(root)
    root.mainloop()
