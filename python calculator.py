import math
import tkinter as tk

class DigitalCalculator(tk.Tk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Digital Calculator")
        self.geometry("350x480")
        self.resizable(False, False)
        self.configure(bg="#1e1e2e")

        self.expression = ""

        # Setup GUI Components
        self._create_display()
        self._create_buttons()

        # Keyboard bindings
        self.bind("<Key>", self._handle_keypress)

    def _create_display(self):
        """Creates the display area for equation and result."""
        display_frame = tk.Frame(self, bg="#1e1e2e", padx=10, pady=10)
        display_frame.pack(expand=True, fill="both")

        # History label
        self.history_label = tk.Label(
            display_frame,
            text="",
            anchor="e",
            bg="#1e1e2e",
            fg="#a6adc8",
            font=("Consolas", 12),
        )
        self.history_label.pack(expand=True, fill="both")

        # Main display
        self.display = tk.Entry(
            display_frame,
            font=("Consolas", 24, "bold"),
            bg="#181825",
            fg="#cdd6f4",
            bd=0,
            justify="right",
            insertbackground="#cdd6f4",
        )
        self.display.pack(expand=True, fill="both", ipady=10)

    def _create_buttons(self):
        """Creates and places the calculator buttons."""
        button_frame = tk.Frame(self, bg="#1e1e2e", padx=10, pady=10)
        button_frame.pack(expand=True, fill="both")

        buttons = [
            ("C", 0, 0, "#f38ba8"),
            ("⌫", 0, 1, "#f9e2af"),
            ("√", 0, 2, "#f9e2af"),
            ("/", 0, 3, "#89b4fa"),
            ("7", 1, 0, "#313244"),
            ("8", 1, 1, "#313244"),
            ("9", 1, 2, "#313244"),
            ("*", 1, 3, "#89b4fa"),
            ("4", 2, 0, "#313244"),
            ("5", 2, 1, "#313244"),
            ("6", 2, 2, "#313244"),
            ("-", 2, 3, "#89b4fa"),
            ("1", 3, 0, "#313244"),
            ("2", 3, 1, "#313244"),
            ("3", 3, 2, "#313244"),
            ("+", 3, 3, "#89b4fa"),
            ("0", 4, 0, "#313244"),
            (".", 4, 1, "#313244"),
            ("=", 4, 2, "#a6e3a1"),
        ]

        for i in range(4):
            button_frame.columnconfigure(i, weight=1)
        for i in range(5):
            button_frame.rowconfigure(i, weight=1)

        for text, row, col, color in buttons:
            colspan = 2 if text == "=" else 1
            btn = tk.Button(
                button_frame,
                text=text,
                font=("Consolas", 16, "bold"),
                bg=color,
                fg="#11111b" if color != "#313244" else "#cdd6f4",
                activebackground="#45475a",
                activeforeground="#cdd6f4",
                bd=0,
                relief="flat",
                command=lambda t=text: self._on_button_click(t),
            )
            btn.grid(
                row=row,
                column=col,
                columnspan=colspan,
                sticky="nsew",
                padx=3,
                pady=3,
            )

    def _on_button_click(self, char):
        """Processes button presses."""
        if char == "C":
            self.expression = ""
            self.history_label.config(text="")
            self._update_display("")

        elif char == "⌫":
            self.expression = self.expression[:-1]
            self._update_display(self.expression)

        elif char == "√":
            try:
                val = float(eval(self.expression))
                if val < 0:
                    raise ValueError
                result = str(math.sqrt(val))
                self.history_label.config(text=f"√({self.expression})")
                self.expression = result
                self._update_display(result)
            except Exception:
                self._update_display("Error")
                self.expression = ""

        elif char == "=":
            self._calculate()

        else:
            self.expression += str(char)
            self._update_display(self.expression)

    def _calculate(self):
        """Evaluates the mathematical expression."""
        try:
            self.history_label.config(text=self.expression + " =")
            result = str(eval(self.expression))

            if result.endswith(".0"):
                result = result[:-2]

            self.expression = result
            self._update_display(result)

        except ZeroDivisionError:
            self.history_label.config(text="")
            self._update_display("Cannot divide by 0")
            self.expression = ""

        except Exception:
            self.history_label.config(text="")
            self._update_display("Error")
            self.expression = ""

    def _update_display(self, text):
        """Updates the display field."""
        self.display.delete(0, tk.END)
        self.display.insert(0, text)

    def _handle_keypress(self, event):
        """Maps keyboard presses to calculator actions."""
        key = event.char

        if key in "0123456789.+-*/":
            self._on_button_click(key)

        elif event.keysym == "Return":
            self._on_button_click("=")

        elif event.keysym == "BackSpace":
            self._on_button_click("⌫")

        elif key.lower() == "c" or event.keysym == "Escape":
            self._on_button_click("C")


if __name__ == "__main__":
    app = DigitalCalculator()
    app.mainloop()

