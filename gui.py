
import customtkinter as ctk
from tkinter import messagebox

from analyzer import (
    analyze_password,
    calculate_strength,
    generate_recommendations
)
from generator import generate_password


# Appearance settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


# Main window
root = ctk.CTk()

root.title("SENTINEL | Password Security Suite")
root.geometry("950x750")
root.minsize(700, 550)
root.configure(fg_color="#101629")


# Scrollable main container
scroll_frame = ctk.CTkScrollableFrame(
    root,
    fg_color="#101629",
    scrollbar_button_color="#7957DB",
    scrollbar_button_hover_color="#A78BFA",
    corner_radius=0
)
scroll_frame.pack(fill="both", expand=True)
# Windows touchpad two-finger scrolling
wheel_remainder = 0

def on_touchpad_scroll(event):
    global wheel_remainder

    wheel_remainder += event.delta

    steps = int(wheel_remainder / 120)
    wheel_remainder -= steps * 120

    if steps != 0:
        scroll_frame._parent_canvas.yview_scroll(
            -steps*50,
            "units"
        )

    return "break"


root.bind_all("<MouseWheel>", on_touchpad_scroll)

# Content container
main_frame = ctk.CTkFrame(
    scroll_frame,
    fg_color="transparent"
)
main_frame.pack(fill="both", expand=True, padx=40, pady=30)

# Header
header = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)
header.pack(fill="x", pady=(0, 25))

logo = ctk.CTkLabel(
    header,
    text="⬡",
    font=("Arial", 38, "bold"),
    text_color="#A78BFA"
)
logo.pack(side="left", padx=(0, 12))

brand_frame = ctk.CTkFrame(header, fg_color="transparent")
brand_frame.pack(side="left")

brand = ctk.CTkLabel(
    brand_frame,
    text="SENTINEL",
    font=("Arial", 22, "bold"),
    text_color="#F1F3FF"
)
brand.pack(anchor="w")

subtitle = ctk.CTkLabel(
    brand_frame,
    text="PASSWORD SECURITY SUITE",
    font=("Arial", 10),
    text_color="#929BB5"
)
subtitle.pack(anchor="w")


# Page title
page_title = ctk.CTkLabel(
    main_frame,
    text="Password Security Analyzer",
    font=("Arial", 27, "bold"),
    text_color="#F1F3FF"
)
page_title.pack(anchor="w")

description = ctk.CTkLabel(
    main_frame,
    text="Evaluate password strength and identify security weaknesses.",
    font=("Arial", 13),
    text_color="#AAB4CE"
)
description.pack(anchor="w", pady=(5, 22))


# Password input card
input_card = ctk.CTkFrame(
    main_frame,
    fg_color="#1A2440",
    corner_radius=16
)
input_card.pack(fill="x", pady=(0, 18))

input_title = ctk.CTkLabel(
    input_card,
    text="PASSWORD INPUT",
    font=("Arial", 12, "bold"),
    text_color="#B9C2DB"
)
input_title.pack(anchor="w", padx=20, pady=(18, 8))

password_entry = ctk.CTkEntry(
    input_card,
    placeholder_text="Enter a fictional test password...",
    show="*",
    height=42,
    font=("Arial", 13),
    fg_color="#101629",
    border_color="#394564",
    text_color="#F1F3FF"
)
password_entry.pack(fill="x", padx=20, pady=(0, 10))


def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.configure(show="")
        show_button.configure(text="Hide")
    else:
        password_entry.configure(show="*")
        show_button.configure(text="Show")


show_button = ctk.CTkButton(
    input_card,
    text="Show",
    width=75,
    height=30,
    fg_color="#303B5C",
    hover_color="#465477",
    command=toggle_password
)
show_button.pack(anchor="e", padx=20, pady=(0, 12))


# Analyze button
analyze_button = ctk.CTkButton(
    input_card,
    text="ANALYZE PASSWORD",
    height=43,
    font=("Arial", 13, "bold"),
    fg_color="#7957DB",
    hover_color="#6242B8",
    corner_radius=10,
    command=lambda: analyze()
)
analyze_button.pack(fill="x", padx=20, pady=(0, 20))



# Results card
results_card = ctk.CTkFrame(
    main_frame,
    fg_color="#1A2440",
    corner_radius=18
)
results_card.pack(fill="x", pady=(0, 20))

results_title = ctk.CTkLabel(
    results_card,
    text="SECURITY ANALYSIS",
    font=("Arial", 13, "bold"),
    text_color="#B9C2DB"
)
results_title.pack(anchor="w", padx=22, pady=(20, 15))


# Score and strength section
score_frame = ctk.CTkFrame(
    results_card,
    fg_color="#101629",
    corner_radius=14
)
score_frame.pack(fill="x", padx=20, pady=(0, 15))

score_label = ctk.CTkLabel(
    score_frame,
    text="SECURITY SCORE",
    font=("Arial", 11, "bold"),
    text_color="#929BB5"
)
score_label.pack(pady=(15, 3))

score_value = ctk.CTkLabel(
    score_frame,
    text="-- / 100",
    font=("Arial", 34, "bold"),
    text_color="#A78BFA"
)
score_value.pack()

strength_label = ctk.CTkLabel(
    score_frame,
    text="NOT ANALYZED",
    font=("Arial", 13, "bold"),
    text_color="#929BB5"
)
strength_label.pack(pady=(3, 15))


# Password checks
checks_title = ctk.CTkLabel(
    results_card,
    text="SECURITY CHECKS",
    font=("Arial", 12, "bold"),
    text_color="#B9C2DB"
)
checks_title.pack(anchor="w", padx=22, pady=(5, 10))

checks_frame = ctk.CTkFrame(
    results_card,
    fg_color="transparent"
)
checks_frame.pack(fill="x", padx=20)

check_labels = {}

check_names = [
    "Minimum length (12 characters)",
    "Uppercase letters",
    "Lowercase letters",
    "Numbers",
    "Special characters",
    "Common password check"
]

for name in check_names:
    check_row = ctk.CTkFrame(
        checks_frame,
        fg_color="#202B49",
        corner_radius=9
    )
    check_row.pack(fill="x", pady=4)

    label = ctk.CTkLabel(
        check_row,
        text=name,
        font=("Arial", 12),
        text_color="#E4E8F5"
    )
    label.pack(side="left", padx=14, pady=11)

    status = ctk.CTkLabel(
        check_row,
        text="NOT TESTED",
        font=("Arial", 10, "bold"),
        text_color="#929BB5"
    )
    status.pack(side="right", padx=14)

    check_labels[name] = status


# Entropy information
entropy_label = ctk.CTkLabel(
    results_card,
    text="Estimated entropy: -- bits",
    font=("Arial", 12),
    text_color="#A78BFA"
)
entropy_label.pack(anchor="w", padx=22, pady=(18, 15))


# Recommendations section
recommendations_title = ctk.CTkLabel(
    results_card,
    text="RECOMMENDATIONS",
    font=("Arial", 12, "bold"),
    text_color="#B9C2DB"
)
recommendations_title.pack(anchor="w", padx=22, pady=(5, 10))

recommendations_frame = ctk.CTkFrame(
    results_card,
    fg_color="#101629",
    corner_radius=12
)
recommendations_frame.pack(fill="x", padx=20, pady=(0, 20))

recommendations_label = ctk.CTkLabel(
    recommendations_frame,
    text="Your recommendations will appear here after analysis.",
    font=("Arial", 12),
    text_color="#AAB4CE",
    justify="left",
    wraplength=750
)
recommendations_label.pack(
    anchor="w",
    padx=16,
    pady=15
)



def analyze():
    password = password_entry.get()

    if not password:
        messagebox.showwarning(
            "Missing password",
            "Please enter a fictional test password."
        )
        return

    results = analyze_password(password)
    strength = calculate_strength(password)
    recommendations = generate_recommendations(password)

    # Update score
    score_value.configure(
        text=f"{strength['score']} / 100"
    )

    strength_colors = {
        "Weak": "#F87171",
        "Moderate": "#FBBF24",
        "Strong": "#34D399"
    }

    strength_label.configure(
        text=strength["rating"].upper(),
        text_color=strength_colors.get(
            strength["rating"], "#AAB4CE"
        )
    )

    # Update individual security checks
    character_types = results["character_types"]

    checks = {
        "Minimum length (12 characters)": results["length_ok"],
        "Uppercase letters": character_types["uppercase"],
        "Lowercase letters": character_types["lowercase"],
        "Numbers": character_types["digits"],
        "Special characters": character_types["special"],
        "Common password check": not results["is_common"]
    }

    for name, passed in checks.items():
        check_labels[name].configure(
            text="PASS" if passed else "FAIL",
            text_color="#34D399" if passed else "#F87171"
        )

    # Update entropy
    entropy_label.configure(
        text=f"Estimated entropy: {results['estimated_entropy']} bits"
    )

    # Update recommendations
    if recommendations:
        recommendation_text = "\n\n".join(
            f"•  {item}" for item in recommendations
        )
    else:
        recommendation_text = "No basic improvements detected."

    recommendations_label.configure(
        text=recommendation_text
    )

    # Clear password from input
    password_entry.delete(0, "end")



# Password generator card
generator_card = ctk.CTkFrame(
    main_frame,
    fg_color="#1A2440",
    corner_radius=16
)
generator_card.pack(fill="x")

generator_title = ctk.CTkLabel(
    generator_card,
    text="SECURE PASSWORD GENERATOR",
    font=("Arial", 12, "bold"),
    text_color="#B9C2DB"
)
generator_title.pack(anchor="w", padx=20, pady=(18, 10))

length_label = ctk.CTkLabel(
    generator_card,
    text="PASSWORD LENGTH",
    font=("Arial", 11, "bold"),
    text_color="#929BB5"
)
length_label.pack(anchor="w", padx=20, pady=(5, 8))

length_entry = ctk.CTkEntry(
    generator_card,
    placeholder_text="Enter length (minimum 12)",
    width=220,
    height=40,
    fg_color="#101629",
    border_color="#7957DB",
    text_color="#F1F3FF",
    font=("Arial", 13)
)
length_entry.insert(0, "16")
length_entry.pack(anchor="w", padx=20, pady=(0, 18))


def generate():
    try:
        length = int(length_entry.get())
        password = generate_password(length)
        generated_password_label.configure(text=password)

    except ValueError as error:
        messagebox.showerror("Invalid input", str(error))


generate_button = ctk.CTkButton(
    generator_card,
    text="GENERATE PASSWORD",
    height=40,
    fg_color="#7957DB",
    hover_color="#6242B8",
    command=generate
)
generate_button.pack(fill="x", padx=20, pady=(0, 12))


password_display = ctk.CTkFrame(
    generator_card,
    fg_color="#101629",
    corner_radius=12
)
password_display.pack(fill="x", padx=20, pady=(0, 15))

generated_password_label = ctk.CTkLabel(
    password_display,
    text="Your generated password will appear here.",
    font=("Consolas", 13),
    text_color="#A78BFA",
    wraplength=700
)
generated_password_label.pack(
    padx=15,
    pady=18
)


def copy_password():
    password = generated_password_label.cget("text")

    if not password or password == "Your generated password will appear here.":
        messagebox.showwarning(
            "Nothing to copy",
            "Generate a password first."
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    messagebox.showinfo("Copied", "Password copied to clipboard.")


copy_button = ctk.CTkButton(
    generator_card,
    text="COPY TO CLIPBOARD",
    height=40,
    width=220,
    font=("Arial", 12, "bold"),
    fg_color="#303B5C",
    hover_color="#465477",
    corner_radius=10,
    command=copy_password
)
copy_button.pack(anchor="w", padx=20, pady=(0, 20))


# Footer
footer = ctk.CTkLabel(
    main_frame,
    text="SENTINEL SECURITY SUITE  •  VERSION 1.0.0",
    font=("Arial", 10),
    text_color="#7885A4"
)
footer.pack(pady=18)


root.mainloop()
