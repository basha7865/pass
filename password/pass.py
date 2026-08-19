import secrets
import string
import tkinter as tk
from tkinter import messagebox


# -------------------------------------------------------------------
# Core Password Generator & Strength Logic
# -------------------------------------------------------------------
def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    """Generates a secure random password based on selected criteria."""
    character_pool = ""

    if use_upper:
        character_pool += string.ascii_uppercase
    if use_lower:
        character_pool += string.ascii_lowercase
    if use_digits:
        character_pool += string.digits
    if use_symbols:
        character_pool += string.punctuation

    # Input validation: Ensure at least one character type is selected
    if not character_pool:
        raise ValueError("Please select at least one character set.")

    # Generate cryptographically secure random password
    password = "".join(
        secrets.choice(character_pool) for _ in range(length)
    )
    return password


def calculate_strength(password):
    """Evaluates password strength based on length and diversity."""
    length = len(password)
    has_upper = any(c in string.ascii_uppercase for c in password)
    has_lower = any(c in string.ascii_lowercase for c in password)
    has_digits = any(c in string.digits for c in password)
    has_symbols = any(c in string.punctuation for c in password)

    score = sum([has_upper, has_lower, has_digits, has_symbols])

    if length >= 12 and score >= 3:
        return "Strong", "green"
    elif length >= 8 and score >= 2:
        return "Medium", "orange"
    else:
        return "Weak", "red"


# -------------------------------------------------------------------
# GUI Application (Tkinter)
# -------------------------------------------------------------------
class PasswordGeneratorApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Secure Password Generator")
        self.root.geometry("420x450")
        self.root.resizable(False, False)

        # Title Label
        title_label = tk.Label(
            root,
            text="Password Generator",
            font=("Helvetica", 16, "bold"),
            pady=10,
        )
        title_label.pack()

        # Length Setting
        length_frame = tk.Frame(root)
        length_frame.pack(fill="x", padx=20, pady=5)  # ✅ Correct: 'padx' and 'pady'
        tk.Label(
            length_frame, text="Password Length:", font=("Helvetica", 10)
        ).pack(side="left")

        self.length_var = tk.IntVar(value=12)
        self.length_spinbox = tk.Spinbox(
            length_frame, from_=4, to=64, textvariable=self.length_var, width=5
        )
        self.length_spinbox.pack(side="right")

        # Options Checkbuttons (Booleans)
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)

        options_frame = tk.LabelFrame(
            root, text="Include Characters", padx=15, pady=10
        )
        options_frame.pack(fill="x", padx=20, pady=10)

        tk.Checkbutton(
            options_frame, text="Uppercase (A-Z)", variable=self.upper_var
        ).pack(anchor="w")
        tk.Checkbutton(
            options_frame, text="Lowercase (a-z)", variable=self.lower_var
        ).pack(anchor="w")
        tk.Checkbutton(
            options_frame, text="Digits (0-9)", variable=self.digits_var
        ).pack(anchor="w")
        tk.Checkbutton(
            options_frame,
            text="Special Characters (!@#$)",
            variable=self.symbols_var,
        ).pack(anchor="w")

        # Action Buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        generate_btn = tk.Button(
            button_frame,
            text="Generate Password",
            command=self.on_generate,
            bg="#007ACC",
            fg="white",
            font=("Helvetica", 10, "bold"),
            padx=10,
            pady=5,
        )
        generate_btn.pack(side="left", padx=5)

        copy_btn = tk.Button(
            button_frame,
            text="Copy",
            command=self.on_copy,
            font=("Helvetica", 10),
            padx=10,
            pady=5,
        )
        copy_btn.pack(side="left", padx=5)

        # Output Field
        self.password_entry = tk.Entry(
            root, font=("Courier", 12), justify="center", width=30
        )
        self.password_entry.pack(pady=10)

        # Strength Indicator Label
        self.strength_label = tk.Label(
            root, text="Strength: -", font=("Helvetica", 10, "bold")
        )
        self.strength_label.pack()

    def on_generate(self):
        """Triggered when user clicks 'Generate Password'."""
        try:
            length = self.length_var.get()
            password = generate_password(
                length=length,
                use_upper=self.upper_var.get(),
                use_lower=self.lower_var.get(),
                use_digits=self.digits_var.get(),
                use_symbols=self.symbols_var.get(),
            )

            # Display password in entry box
            self.password_entry.delete(0, tk.END)
            self.password_entry.insert(0, password)

            # Update strength feedback
            strength_text, color = calculate_strength(password)
            self.strength_label.config(
                text=f"Strength: {strength_text}", fg=color
            )

        except ValueError as err:
            messagebox.showerror("Error", str(err))

    def on_copy(self):
        """Triggered when user clicks 'Copy'."""
        password = self.password_entry.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Success", "Password copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No password to copy!")


# -------------------------------------------------------------------
# Entry Point
# -------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()