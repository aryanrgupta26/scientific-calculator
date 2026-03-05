import math
import re

class CLIScientificCalculator:
    """Command-line scientific calculator."""
    
    def __init__(self):
        self.history = []
    
    def show_menu(self):
        """Display the menu of operations."""
        print("\n" + "="*50)
        print("       SCIENTIFIC CALCULATOR")
        print("="*50)
        print("\nBasic Operations:")
        print("  +, -, *, /    : Addition, Subtraction, Multiply, Divide")
        print("  **            : Power/Exponentiation")
        print("  %             : Modulo")
        print("\nScientific Functions:")
        print("  sin(x)        : Sine (in radians)")
        print("  cos(x)        : Cosine (in radians)")
        print("  tan(x)        : Tangent (in radians)")
        print("  sqrt(x)       : Square Root")
        print("  log(x)        : Natural Logarithm")
        print("  log10(x)      : Logarithm base 10")
        print("  abs(x)        : Absolute Value")
        print("  x**2          : Square")
        print("\nConstants:")
        print("  pi            : π (3.14159...)")
        print("  e             : Euler's number (2.71828...)")
        print("  rad(deg)      : Convert degrees to radians")
        print("  deg(rad)      : Convert radians to degrees")
        print("\nOther Commands:")
        print("  history       : Show calculation history")
        print("  help          : Show this menu")
        print("  quit/exit     : Exit the calculator")
        print("="*50)
    
    def convert_radians(self, expr):
        """Convert degree notation to radians."""
        # Replace deg(x) with radians conversion
        expr = re.sub(r'deg\(([^)]+)\)', lambda m: f'({m.group(1)}*{math.pi}/180)', expr)
        # Replace rad(x) with radians conversion
        expr = re.sub(r'rad\(([^)]+)\)', lambda m: f'({m.group(1)}*{math.pi}/180)', expr)
        return expr
    
    def calculate(self, expression):
        """Evaluate the mathematical expression."""
        try:
            # Clean up expression
            expr = expression.strip()
            if not expr:
                return None
            
            # Replace constants
            expr = expr.replace("pi", str(math.pi))
            expr = expr.replace("e", str(math.e))
            
            # Handle degree/radian conversions
            expr = self.convert_radians(expr)
            
            # Create safe mathematical environment
            safe_dict = {
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "sqrt": math.sqrt,
                "abs": abs,
                "log": math.log,
                "log10": math.log10,
                "exp": math.exp,
                "ceil": math.ceil,
                "floor": math.floor,
                "factorial": math.factorial,
                "__builtins__": {}
            }
            
            # Evaluate expression
            result = eval(expr, safe_dict)
            
            # Round if necessary
            if isinstance(result, float):
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
            
            # Store in history
            self.history.append(f"{expression} = {result}")
            
            return result
        
        except ZeroDivisionError:
            return "Error: Division by zero"
        except ValueError as e:
            return f"Error: Invalid input - {str(e)}"
        except NameError as e:
            return f"Error: Unknown function or variable - {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def show_history(self):
        """Display calculation history."""
        if not self.history:
            print("No calculation history yet.")
        else:
            print("\nCalculation History:")
            print("-" * 40)
            for i, calc in enumerate(self.history[-10:], 1):
                print(f"{i}. {calc}")
    
    def run(self):
        """Run the calculator in interactive mode."""
        print("\nWelcome to the Scientific Calculator!")
        print('Type "help" for available operations or "quit" to exit.')
        
        while True:
            try:
                user_input = input("\n> ").strip()
                
                if not user_input:
                    continue
                elif user_input.lower() == "quit" or user_input.lower() == "exit":
                    print("Thank you for using Scientific Calculator!")
                    break
                elif user_input.lower() == "help":
                    self.show_menu()
                elif user_input.lower() == "history":
                    self.show_history()
                else:
                    result = self.calculate(user_input)
                    if result is not None:
                        print(f"Result: {result}")
            
            except KeyboardInterrupt:
                print("\n\nCalculator interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"Error: {str(e)}")

if __name__ == "__main__":
    calculator = CLIScientificCalculator()
    calculator.run()
