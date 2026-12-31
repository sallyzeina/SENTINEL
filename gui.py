
import customtkinter as ctk
import json
from pathlib import Path

from analyzer import (
    analyze_password,
    calculate_strength,
    generate_recommendations
)
from generator import generate_password


# =========================================================
# SENTINEL CONFIGURATION
# =========================================================

APP_VERSION = "2.0.0"
SETTINGS_FILE = Path(__file__).parent / "sentinel_settings.json"

ctk.set_default_color_theme("blue")


# =========================================================
# MAIN APPLICATION
# =========================================================

class SentinelApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SENTINEL | Password Security Suite")
        self.geometry("1200x750")
        self.minsize(950, 650)

        self.theme = self.load_theme()
        self.apply_theme()

        self.create_layout()
        self.show_dashboard()

    # =====================================================
    # THEME MANAGEMENT
    # =====================================================

    def load_theme(self):
        try:
            if SETTINGS_FILE.exists():
                with open(SETTINGS_FILE, "r", encoding="utf-8") as file:
                    settings = json.load(file)

                theme = settings.get("theme", "Dark")

                if theme in ("Dark", "Light", "System"):
                    return theme

        except (OSError, json.JSONDecodeError):
            pass

        return "Dark"

    def save_theme(self):
        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
                json.dump({"theme": self.theme}, file, indent=4)

        except OSError:
            pass

    def apply_theme(self):
        ctk.set_appearance_mode(self.theme.lower())

        effective_theme = ctk.get_appearance_mode()

        if effective_theme == "Light":
            self.colors = {
                "bg": "#F1F5F9",
                "sidebar": "#FFFFFF",
                "card": "#FFFFFF",
                "card_alt": "#F8FAFC",
                "input": "#F1F5F9",
                "border": "#CBD5E1",
                "accent": "#7C3AED",
                "accent_hover": "#6D28D9",
                "accent_soft": "#EDE9FE",
                "text": "#172033",
                "muted": "#64748B",
                "success": "#16A34A",
                "warning": "#D97706",
                "danger": "#DC2626",
                "button": "#E2E8F0",
                "button_hover": "#CBD5E1",
                "hero": "#EDE9FE",
                "hero_text": "#4C1D95",
                "hero_muted": "#6D28D9",
                "active": "#EDE9FE",
                "track": "#CBD5E1",
                "status_bg": "#DCFCE7",
                "status_text": "#15803D"
            }

        else:
            self.colors = {
                "bg": "#0B1020",
                "sidebar": "#10182B",
                "card": "#151F35",
                "card_alt": "#10182B",
                "input": "#0B1020",
                "border": "#344766",
                "accent": "#8B5CF6",
                "accent_hover": "#7045D5",
                "accent_soft": "#292052",
                "text": "#F1F5F9",
                "muted": "#94A3B8",
                "success": "#4ADE80",
                "warning": "#FBBF24",
                "danger": "#F87171",
                "button": "#263653",
                "button_hover": "#344766",
                "hero": "#1B1740",
                "hero_text": "#C4B5FD",
                "hero_muted": "#A78BFA",
                "active": "#292052",
                "track": "#263653",
                "status_bg": "#172C2A",
                "status_text": "#4ADE80"
            }

        self.configure(fg_color=self.colors["bg"])

    def change_theme(self, selected_theme):
        self.theme = selected_theme
        self.save_theme()
        self.apply_theme()

        self.create_layout()
        self.show_settings()

    # =====================================================
    # COLOR HELPERS
    # =====================================================

    def color(self, name):
        return self.colors[name]

    def make_card(self, parent, **kwargs):
        return ctk.CTkFrame(
            parent,
            fg_color=self.color("card"),
            corner_radius=14,
            **kwargs
        )

    def make_label(self, parent, text, size=12, bold=False,
                   color="text", **kwargs):

        return ctk.CTkLabel(
            parent,
            text=text,
            font=("Arial", size, "bold" if bold else "normal"),
            text_color=self.color(color),
            **kwargs
        )

    def make_button(self, parent, text, command,
                    primary=False, **kwargs):

        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            fg_color=(
                self.color("accent")
                if primary else self.color("button")
            ),
            hover_color=(
                self.color("accent_hover")
                if primary else self.color("button_hover")
            ),
            text_color=(
                "#FFFFFF" if primary else self.color("text")
            ),
            corner_radius=9,
            font=("Arial", 11, "bold"),
            **kwargs
        )

    # =====================================================
    # MAIN LAYOUT
    # =====================================================

    def create_layout(self):

        for widget in self.winfo_children():
            widget.destroy()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(
            self,
            width=230,
            corner_radius=0,
            fg_color=self.color("sidebar")
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        self.main_area = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color=self.color("bg")
        )
        self.main_area.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=25,
            pady=25
        )

        self.create_sidebar()

    # =====================================================
    # SIDEBAR
    # =====================================================

    def create_sidebar(self):

        logo = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        logo.pack(fill="x", padx=20, pady=(30, 5))

        self.make_label(
            logo, "⬡", 30, True, "accent"
        ).pack(side="left", padx=(0, 8))

        self.make_label(
            logo, "SENTINEL", 23, True
        ).pack(side="left")

        self.make_label(
            self.sidebar,
            "PASSWORD SECURITY SUITE",
            9, True, "muted"
        ).pack(anchor="w", padx=25, pady=(0, 35))

        self.make_label(
            self.sidebar, "WORKSPACE", 9, True, "muted"
        ).pack(anchor="w", padx=22, pady=(0, 10))

        self.nav_buttons = {}

        self.create_nav_button("Dashboard", self.show_dashboard)
        self.create_nav_button("Password Analyzer", self.show_analyzer)
        self.create_nav_button("Password Generator", self.show_generator)

        self.make_label(
            self.sidebar, "PREFERENCES", 9, True, "muted"
        ).pack(anchor="w", padx=22, pady=(25, 10))

        self.create_nav_button("Settings", self.show_settings)

        footer = ctk.CTkFrame(
            self.sidebar,
            fg_color=self.color("card"),
            corner_radius=10
        )
        footer.pack(side="bottom", fill="x", padx=14, pady=18)

        self.make_label(
            footer,
            f"SENTINEL  /  V{APP_VERSION}",
            10, True
        ).pack(anchor="w", padx=12, pady=(10, 2))

        self.make_label(
            footer,
            "Secure. Analyze. Protect.",
            9, color="muted"
        ).pack(anchor="w", padx=12, pady=(0, 10))

    def create_nav_button(self, text, command):

        button = ctk.CTkButton(
            self.sidebar,
            text="   " + text,
            command=command,
            height=43,
            corner_radius=9,
            fg_color="transparent",
            hover_color=self.color("card"),
            text_color=self.color("muted"),
            anchor="w",
            font=("Arial", 12),
            border_spacing=10
        )

        button.pack(fill="x", padx=12, pady=3)
        self.nav_buttons[text] = button

    def set_active_nav(self, active_page):

        for name, button in self.nav_buttons.items():

            if name == active_page:
                button.configure(
                    fg_color=self.color("active"),
                    text_color=self.color("accent")
                )
            else:
                button.configure(
                    fg_color="transparent",
                    text_color=self.color("muted"),
                    hover_color=self.color("card")
                )

    # =====================================================
    # PAGE MANAGEMENT
    # =====================================================

    def clear_page(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()

    def page_header(self, section, title, subtitle, parent=None):

        if parent is None:
            parent = self.main_area

        self.make_label(
            parent, section, 10, True, "accent"
        ).pack(anchor="w", pady=(5, 3))

        self.make_label(
            parent, title, 30, True
        ).pack(anchor="w")

        self.make_label(
            parent, subtitle, 12, color="muted"
        ).pack(anchor="w", pady=(5, 22))

    # =====================================================
    # DASHBOARD
    # =====================================================

    def show_dashboard(self):

        self.set_active_nav("Dashboard")
        self.clear_page()

        header = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        header.pack(fill="x", pady=(5, 20))

        left = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )
        left.pack(side="left")

        self.make_label(
            left, "SECURITY WORKSPACE", 10, True, "accent"
        ).pack(anchor="w")

        self.make_label(
            left, "Command Center", 30, True
        ).pack(anchor="w", pady=(3, 0))

        self.make_label(
            left,
            "Your central workspace for password security.",
            12, color="muted"
        ).pack(anchor="w", pady=(3, 0))

        status = ctk.CTkFrame(
            header,
            fg_color=self.color("status_bg"),
            corner_radius=20
        )
        status.pack(side="right", pady=12)

        ctk.CTkLabel(
            status,
            text="●  SYSTEM READY",
            font=("Arial", 10, "bold"),
            text_color=self.color("status_text")
        ).pack(padx=15, pady=8)

        # HERO

        hero = ctk.CTkFrame(
            self.main_area,
            fg_color=self.color("hero"),
            corner_radius=18,
            height=175
        )
        hero.pack(fill="x", pady=(0, 22))
        hero.pack_propagate(False)

        hero_left = ctk.CTkFrame(
            hero,
            fg_color="transparent"
        )
        hero_left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        ctk.CTkLabel(
            hero_left,
            text=f"PASSWORD SECURITY  /  SENTINEL V{APP_VERSION}",
            font=("Arial", 10, "bold"),
            text_color=self.color("hero_muted")
        ).pack(anchor="w")

        ctk.CTkLabel(
            hero_left,
            text="Take control of your\npassword security.",
            font=("Arial", 23, "bold"),
            text_color=self.color("hero_text"),
            justify="left"
        ).pack(anchor="w", pady=(10, 5))

        ctk.CTkLabel(
            hero_left,
            text="Identify weaknesses. Generate stronger credentials.\nMake every password count.",
            font=("Arial", 11),
            text_color=self.color("hero_muted"),
            justify="left"
        ).pack(anchor="w")

        hero_right = ctk.CTkFrame(
            hero,
            fg_color=self.color("active"),
            corner_radius=15,
            width=125
        )
        hero_right.pack(
            side="right",
            padx=25,
            pady=22,
            fill="y"
        )
        hero_right.pack_propagate(False)

        ctk.CTkLabel(
            hero_right,
            text="⬡",
            font=("Arial", 48),
            text_color=self.color("accent")
        ).pack(expand=True, pady=(8, 0))

        ctk.CTkLabel(
            hero_right,
            text="SECURE ACCESS",
            font=("Arial", 9, "bold"),
            text_color=self.color("hero_text")
        ).pack(pady=(0, 15))

        # MODULE CARDS

        section = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        section.pack(fill="x", pady=(0, 12))

        self.make_label(
            section, "SECURITY MODULES", 12, True
        ).pack(side="left")

        self.make_label(
            section, "03 AVAILABLE", 9, True, "muted"
        ).pack(side="right")

        cards_frame = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        cards_frame.pack(fill="x", pady=(0, 22))

        for column in range(3):
            cards_frame.grid_columnconfigure(column, weight=1)

        modules = [
            (
                "01", "PASSWORD ANALYZER",
                "Evaluate strength, detect common passwords and identify predictable patterns.",
                "accent", self.show_analyzer
            ),
            (
                "02", "SECURE GENERATOR",
                "Create random passwords using customizable character combinations.",
                "success", self.show_generator
            ),
            (
                "03", "SECURITY INSIGHTS",
                "Explore password requirements and understand potential weaknesses.",
                "warning", self.show_analyzer
            )
        ]

        for column, (number, title, description, accent, command) in enumerate(modules):

            card = self.make_card(
                cards_frame,
                height=150
            )
            card.grid(
                row=0,
                column=column,
                sticky="nsew",
                padx=6
            )
            card.grid_propagate(False)

            self.make_label(
                card, number, 22, True, accent
            ).pack(anchor="w", padx=17, pady=(15, 5))

            self.make_label(
                card, title, 11, True
            ).pack(anchor="w", padx=17)

            self.make_label(
                card,
                description,
                10,
                color="muted",
                wraplength=190,
                justify="left"
            ).pack(anchor="w", padx=17, pady=(7, 0))

            ctk.CTkButton(
                card,
                text="OPEN MODULE  →",
                command=command,
                height=28,
                fg_color="transparent",
                hover_color=self.color("button"),
                text_color=self.color(accent),
                font=("Arial", 9, "bold"),
                anchor="w"
            ).pack(anchor="w", padx=10, pady=(5, 5))

        # QUICK LAUNCH

        bottom = self.make_card(self.main_area)
        bottom.pack(fill="x")

        self.make_label(
            bottom, "QUICK LAUNCH", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(17, 10))

        buttons = ctk.CTkFrame(
            bottom,
            fg_color="transparent"
        )
        buttons.pack(fill="x", padx=18, pady=(0, 18))

        self.make_button(
            buttons,
            "⌕   Analyze Password",
            self.show_analyzer,
            primary=True,
            height=42
        ).pack(side="left", fill="x", expand=True, padx=(0, 7))

        self.make_button(
            buttons,
            "＋   Generate Password",
            self.show_generator,
            height=42
        ).pack(side="left", fill="x", expand=True, padx=(7, 0))

    # =====================================================
    # PASSWORD ANALYZER
    # =====================================================

    def show_analyzer(self):

        self.set_active_nav("Password Analyzer")
        self.clear_page()

        self.page_header(
            "SECURITY MODULE  /  01",
            "Password Analyzer",
            "Evaluate password strength and identify potential security weaknesses."
        )

        input_card = self.make_card(self.main_area)
        input_card.pack(fill="x", pady=(0, 18))

        self.make_label(
            input_card, "PASSWORD INPUT", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(18, 10))

        password_entry = ctk.CTkEntry(
            input_card,
            height=45,
            placeholder_text="Enter a password to analyze...",
            show="•",
            font=("Arial", 13),
            fg_color=self.color("input"),
            border_color=self.color("border"),
            text_color=self.color("text")
        )
        password_entry.pack(fill="x", padx=20)

        show_password = ctk.BooleanVar(value=False)

        def toggle_password():
            password_entry.configure(
                show="" if show_password.get() else "•"
            )

        ctk.CTkCheckBox(
            input_card,
            text="Show password",
            variable=show_password,
            command=toggle_password,
            font=("Arial", 10),
            text_color=self.color("muted"),
            fg_color=self.color("accent")
        ).pack(anchor="w", padx=20, pady=(10, 15))

        buttons_frame = ctk.CTkFrame(
            input_card,
            fg_color="transparent"
        )
        buttons_frame.pack(fill="x", padx=20, pady=(0, 20))

        results_frame = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        results_frame.pack(fill="both", expand=True)

        self.make_label(
            results_frame, "ANALYSIS RESULTS", 12, True
        ).pack(anchor="w", pady=(0, 10))

        result_card = ctk.CTkScrollableFrame(
            results_frame,
            fg_color=self.color("card"),
            corner_radius=14,
            scrollbar_button_color=self.color("accent"),
            scrollbar_button_hover_color=self.color("accent_hover")
        )
        result_card.pack(fill="both", expand=True)

        score_panel = ctk.CTkFrame(
            result_card,
            fg_color=self.color("card_alt"),
            corner_radius=12
        )
        score_panel.pack(fill="x", padx=18, pady=(18, 20))

        score_header = ctk.CTkFrame(
            score_panel,
            fg_color="transparent"
        )
        score_header.pack(fill="x", padx=18, pady=(15, 5))

        score_left = ctk.CTkFrame(
            score_header,
            fg_color="transparent"
        )
        score_left.pack(side="left")

        self.make_label(
            score_left, "OVERALL ASSESSMENT", 10, True, "muted"
        ).pack(anchor="w")

        rating_label = self.make_label(
            score_left, "AWAITING ANALYSIS", 17, True, "muted"
        )
        rating_label.pack(anchor="w", pady=(7, 0))

        score_right = ctk.CTkFrame(
            score_header,
            fg_color="transparent"
        )
        score_right.pack(side="right")

        score_label = self.make_label(
            score_right, "-- / 100", 27, True
        )
        score_label.pack(anchor="e")

        self.make_label(
            score_right, "SECURITY SCORE", 9, True, "muted"
        ).pack(anchor="e")

        strength_bar = ctk.CTkProgressBar(
            score_panel,
            height=10,
            corner_radius=6,
            progress_color=self.color("accent"),
            fg_color=self.color("track")
        )
        strength_bar.pack(fill="x", padx=18, pady=(15, 18))
        strength_bar.set(0)

        self.make_label(
            result_card, "SECURITY CHECKS", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(0, 12))

        checks_container = ctk.CTkFrame(
            result_card,
            fg_color="transparent"
        )
        checks_container.pack(fill="x", padx=15)

        checks_container.grid_columnconfigure(0, weight=1)
        checks_container.grid_columnconfigure(1, weight=1)

        entropy_label = self.make_label(
            result_card,
            "Estimated entropy: -- bits",
            11,
            color="accent"
        )
        entropy_label.pack(anchor="w", padx=20, pady=15)

        recommendations_panel = ctk.CTkFrame(
            result_card,
            fg_color=self.color("card_alt"),
            corner_radius=12
        )
        recommendations_panel.pack(
            fill="x", padx=18, pady=(0, 20)
        )

        self.make_label(
            recommendations_panel,
            "SECURITY RECOMMENDATIONS",
            11, True, "accent"
        ).pack(anchor="w", padx=18, pady=(16, 5))

        self.make_label(
            recommendations_panel,
            "Suggested improvements based on your analysis.",
            10, color="muted"
        ).pack(anchor="w", padx=18, pady=(0, 12))

        recommendations_container = ctk.CTkFrame(
            recommendations_panel,
            fg_color="transparent"
        )
        recommendations_container.pack(
            fill="x", padx=12, pady=(0, 12)
        )

        # ANALYZE FUNCTION

        def analyze_input():

            password = password_entry.get()

            if not password:
                rating_label.configure(
                    text="PLEASE ENTER A PASSWORD",
                    text_color=self.color("danger")
                )
                score_label.configure(text="-- / 100")
                strength_bar.set(0)
                return

            results = analyze_password(password)
            strength = calculate_strength(password)
            recommendations = generate_recommendations(password)

            score = strength["score"]
            rating = strength["rating"]

            rating_colors = {
                "Strong": self.color("success"),
                "Moderate": self.color("warning"),
                "Weak": self.color("danger")
            }

            rating_color = rating_colors.get(
                rating, self.color("muted")
            )

            score_label.configure(text=f"{score} / 100")

            rating_label.configure(
                text=rating.upper() + " PASSWORD",
                text_color=rating_color
            )

            strength_bar.set(score / 100)
            strength_bar.configure(progress_color=rating_color)

            character_types = results["character_types"]

            checks = [
                ("Minimum length (12+)", results["length_ok"]),
                ("Uppercase letters", character_types["uppercase"]),
                ("Lowercase letters", character_types["lowercase"]),
                ("Numbers", character_types["digits"]),
                ("Special characters", character_types["special"]),
                ("Not found in common password list", not results["is_common"]),
                ("No predictable patterns detected",
                 len(results["predictable_patterns"]) == 0)
            ]

            for widget in checks_container.winfo_children():
                widget.destroy()

            for index, (name, passed) in enumerate(checks):

                check_card = ctk.CTkFrame(
                    checks_container,
                    fg_color=self.color("card_alt"),
                    corner_radius=8
                )

                check_card.grid(
                    row=index // 2,
                    column=index % 2,
                    sticky="ew",
                    padx=5,
                    pady=5
                )

                indicator = (
                    self.color("success")
                    if passed else self.color("danger")
                )

                ctk.CTkLabel(
                    check_card,
                    text="●" if passed else "✕",
                    font=("Arial", 13, "bold"),
                    text_color=indicator
                ).pack(side="left", padx=(12, 8), pady=12)

                ctk.CTkLabel(
                    check_card,
                    text=name,
                    font=("Arial", 10),
                    text_color=self.color("text"),
                    wraplength=260,
                    justify="left"
                ).pack(side="left", padx=(0, 8), pady=12)

            entropy_label.configure(
                text=f"Estimated entropy: {results['estimated_entropy']} bits"
            )

            for widget in recommendations_container.winfo_children():
                widget.destroy()

            if not recommendations:
                recommendations = ["No basic improvements detected."]

            for recommendation in recommendations:

                row = ctk.CTkFrame(
                    recommendations_container,
                    fg_color=self.color("card"),
                    corner_radius=8
                )
                row.pack(fill="x", pady=4)

                self.make_label(
                    row, "›", 20, True, "accent"
                ).pack(side="left", padx=(12, 8), pady=5)

                self.make_label(
                    row,
                    recommendation,
                    10,
                    color="text",
                    wraplength=750,
                    justify="left"
                ).pack(
                    side="left",
                    fill="x",
                    expand=True,
                    padx=(0, 12),
                    pady=10
                )

        def clear_analysis():

            password_entry.delete(0, "end")

            show_password.set(False)
            password_entry.configure(show="•")

            rating_label.configure(
                text="AWAITING ANALYSIS",
                text_color=self.color("muted")
            )

            score_label.configure(text="-- / 100")
            strength_bar.set(0)
            strength_bar.configure(
                progress_color=self.color("accent")
            )

            for widget in checks_container.winfo_children():
                widget.destroy()

            entropy_label.configure(
                text="Estimated entropy: -- bits"
            )

            for widget in recommendations_container.winfo_children():
                widget.destroy()

        self.make_button(
            buttons_frame,
            "ANALYZE PASSWORD  →",
            analyze_input,
            primary=True,
            height=43
        ).pack(side="left", fill="x", expand=True, padx=(0, 8))

        self.make_button(
            buttons_frame,
            "CLEAR",
            clear_analysis,
            height=43,
            width=110
        ).pack(side="right")

    # =====================================================
    # PASSWORD GENERATOR
    # =====================================================

    def show_generator(self):

        self.set_active_nav("Password Generator")
        self.clear_page()

        self.page_header(
            "SECURITY MODULE  /  02",
            "Password Generator",
            "Generate secure, unpredictable passwords with customizable settings."
        )

        settings_card = self.make_card(self.main_area)
        settings_card.pack(fill="x", pady=(0, 18))

        self.make_label(
            settings_card, "GENERATION SETTINGS", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(18, 15))

        length_header = ctk.CTkFrame(
            settings_card,
            fg_color="transparent"
        )
        length_header.pack(fill="x", padx=20)

        self.make_label(
            length_header, "Password Length", 12, True
        ).pack(side="left")

        length_label = self.make_label(
            length_header, "16 characters", 12, True, "accent"
        )
        length_label.pack(side="right")

        length_slider = ctk.CTkSlider(
            settings_card,
            from_=12,
            to=32,
            number_of_steps=20,
            height=18,
            progress_color=self.color("accent"),
            button_color=self.color("accent"),
            button_hover_color=self.color("accent_hover"),
            command=lambda value: length_label.configure(
                text=f"{int(value)} characters"
            )
        )
        length_slider.set(16)
        length_slider.pack(fill="x", padx=20, pady=(12, 20))

        self.make_label(
            settings_card, "CHARACTER TYPES", 10, True, "muted"
        ).pack(anchor="w", padx=20, pady=(0, 12))

        options_frame = ctk.CTkFrame(
            settings_card,
            fg_color="transparent"
        )
        options_frame.pack(fill="x", padx=20, pady=(0, 20))
        options_frame.grid_columnconfigure((0, 1), weight=1)

        lowercase_var = ctk.BooleanVar(value=True)
        uppercase_var = ctk.BooleanVar(value=True)
        digits_var = ctk.BooleanVar(value=True)
        symbols_var = ctk.BooleanVar(value=True)

        options = [
            ("Lowercase letters  (a-z)", lowercase_var),
            ("Uppercase letters  (A-Z)", uppercase_var),
            ("Numbers  (0-9)", digits_var),
            ("Symbols  (!@#...)", symbols_var)
        ]

        for index, (label, variable) in enumerate(options):

            ctk.CTkCheckBox(
                options_frame,
                text=label,
                variable=variable,
                font=("Arial", 11),
                text_color=self.color("text"),
                fg_color=self.color("accent"),
                hover_color=self.color("accent_hover"),
                border_color=self.color("muted")
            ).grid(
                row=index // 2,
                column=index % 2,
                sticky="w",
                padx=5,
                pady=9
            )

        output_card = self.make_card(self.main_area)
        output_card.pack(fill="x")

        self.make_label(
            output_card, "GENERATED PASSWORD", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(15, 10))

        password_output = ctk.CTkEntry(
            output_card,
            height=48,
            font=("Consolas", 15),
            fg_color=self.color("input"),
            border_color=self.color("border"),
            text_color=self.color("accent"),
            justify="center"
        )
        password_output.pack(fill="x", padx=20)

        strength_frame = ctk.CTkFrame(
            output_card,
            fg_color="transparent"
        )
        strength_frame.pack(fill="x", padx=20, pady=(12, 5))

        strength_header = ctk.CTkFrame(
            strength_frame,
            fg_color="transparent"
        )
        strength_header.pack(fill="x")

        self.make_label(
            strength_header, "SECURITY STRENGTH", 10, True, "muted"
        ).pack(side="left")

        strength_label = self.make_label(
            strength_header, "NOT GENERATED", 10, True, "muted"
        )
        strength_label.pack(side="right")

        strength_bar = ctk.CTkProgressBar(
            strength_frame,
            height=8,
            progress_color=self.color("accent"),
            fg_color=self.color("track")
        )
        strength_bar.pack(fill="x", pady=(10, 5))
        strength_bar.set(0)

        output_actions = ctk.CTkFrame(
            output_card,
            fg_color="transparent"
        )
        output_actions.pack(fill="x", padx=20, pady=(10, 15))

        visibility_var = ctk.BooleanVar(value=True)

        def toggle_output_visibility():

            password_output.configure(
                show="" if visibility_var.get() else "•"
            )

        ctk.CTkCheckBox(
            output_actions,
            text="Show password",
            variable=visibility_var,
            command=toggle_output_visibility,
            font=("Arial", 10),
            text_color=self.color("muted"),
            fg_color=self.color("accent")
        ).pack(side="left")

        def copy_password():

            password = password_output.get()

            if password:
                self.clipboard_clear()
                self.clipboard_append(password)
                copy_button.configure(text="COPIED!")

        copy_button = self.make_button(
            output_actions,
            "COPY",
            copy_password,
            width=110,
            height=35
        )
        copy_button.pack(side="right")

        def generate():

            selected_types = [
                lowercase_var.get(),
                uppercase_var.get(),
                digits_var.get(),
                symbols_var.get()
            ]

            if sum(selected_types) < 2:

                password_output.delete(0, "end")
                password_output.insert(
                    0, "Select at least two character types"
                )

                strength_label.configure(
                    text="INVALID SETTINGS",
                    text_color=self.color("danger")
                )

                strength_bar.set(0)
                copy_button.configure(text="COPY")
                return

            try:

                password = generate_password(
                    length=int(length_slider.get()),
                    use_lowercase=lowercase_var.get(),
                    use_uppercase=uppercase_var.get(),
                    use_digits=digits_var.get(),
                    use_symbols=symbols_var.get()
                )

                password_output.delete(0, "end")
                password_output.insert(0, password)

                strength = calculate_strength(password)
                score = strength["score"]
                rating = strength["rating"]

                rating_colors = {
                    "Strong": self.color("success"),
                    "Moderate": self.color("warning"),
                    "Weak": self.color("danger")
                }

                rating_color = rating_colors.get(
                    rating, self.color("muted")
                )

                strength_label.configure(
                    text=f"{rating.upper()}  /  {score}%",
                    text_color=rating_color
                )

                strength_bar.set(score / 100)
                strength_bar.configure(
                    progress_color=rating_color
                )

                visibility_var.set(True)
                password_output.configure(show="")
                copy_button.configure(text="COPY")

            except ValueError as error:

                password_output.delete(0, "end")
                password_output.insert(0, str(error))

                strength_label.configure(
                    text="GENERATION ERROR",
                    text_color=self.color("danger")
                )

                strength_bar.set(0)

        self.make_button(
            settings_card,
            "GENERATE SECURE PASSWORD  →",
            generate,
            primary=True,
            height=45
        ).pack(fill="x", padx=20, pady=(0, 20))

    # =====================================================
    # SETTINGS
    # =====================================================

    
    
    def show_settings(self):

        self.set_active_nav("Settings")
        self.clear_page()

        # SCROLLABLE SETTINGS PAGE
        settings_scroll = ctk.CTkScrollableFrame(
            self.main_area,
            fg_color="transparent",
            corner_radius=0,
            scrollbar_button_color=self.color("accent"),
            scrollbar_button_hover_color=self.color("accent_hover")
        )
        settings_scroll.pack(fill="both", expand=True)

        self.page_header(
            "PREFERENCES  /  CONFIGURATION",
            "Settings",
            "Customize your SENTINEL workspace and security preferences.",
            parent=settings_scroll
        )

        # APPEARANCE
        appearance_card = self.make_card(settings_scroll)
        appearance_card.pack(fill="x", pady=(0, 15))

        self.make_label(
            appearance_card, "APPEARANCE", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(17, 12))

        appearance_row = ctk.CTkFrame(
            appearance_card,
            fg_color="transparent"
        )
        appearance_row.pack(fill="x", padx=20, pady=(0, 17))

        self.make_label(
            appearance_row, "Interface theme", 12, True
        ).pack(side="left")

        theme_selector = ctk.CTkOptionMenu(
            appearance_row,
            values=["Dark", "Light", "System"],
            command=self.change_theme,
            variable=ctk.StringVar(value=self.theme),
            fg_color=self.color("accent"),
            button_color=self.color("accent"),
            button_hover_color=self.color("accent_hover"),
            dropdown_fg_color=self.color("card"),
            dropdown_text_color=self.color("text"),
            text_color="#FFFFFF",
            width=145
        )
        theme_selector.pack(side="right")

        self.make_label(
            appearance_card,
            "Your appearance preference is saved automatically.",
            10, color="muted"
        ).pack(anchor="w", padx=20, pady=(0, 14))

        # SECURITY
        security_card = self.make_card(settings_scroll)
        security_card.pack(fill="x", pady=(0, 15))

        self.make_label(
            security_card, "SECURITY PREFERENCES", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(17, 12))

        security_row = ctk.CTkFrame(
            security_card,
            fg_color="transparent"
        )
        security_row.pack(fill="x", padx=20, pady=(0, 17))

        self.make_label(
            security_row, "Password analysis", 12, True
        ).pack(side="left")

        self.make_label(
            security_row, "LOCAL PROCESSING", 10, True, "success"
        ).pack(side="right")

        self.make_label(
            security_card,
            "Passwords entered for analysis are processed locally by this application.",
            10, color="muted", wraplength=850, justify="left"
        ).pack(anchor="w", padx=20, pady=(0, 14))

        # GENERATOR DEFAULTS
        generator_card = self.make_card(settings_scroll)
        generator_card.pack(fill="x", pady=(0, 15))

        self.make_label(
            generator_card, "GENERATOR DEFAULTS", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(17, 12))

        self.make_label(
            generator_card,
            "Recommended minimum password length: 12 characters",
            12
        ).pack(anchor="w", padx=20, pady=(0, 8))

        self.make_label(
            generator_card,
            "Default generated length: 16 characters",
            12
        ).pack(anchor="w", padx=20, pady=(0, 17))

        # ABOUT
        about_card = self.make_card(settings_scroll)
        about_card.pack(fill="x", pady=(0, 15))

        self.make_label(
            about_card, "ABOUT SENTINEL", 11, True, "muted"
        ).pack(anchor="w", padx=20, pady=(17, 12))

        self.make_label(
            about_card, "⬡  SENTINEL", 24, True, "accent"
        ).pack(anchor="w", padx=20)

        self.make_label(
            about_card,
            "Password Security & Analysis Suite",
            13, True
        ).pack(anchor="w", padx=20, pady=(5, 8))

        self.make_label(
            about_card,
            "SENTINEL is a desktop application designed to help users "
            "evaluate password security, identify common weaknesses, "
            "and generate stronger passwords through customizable "
            "security settings.",
            11,
            color="muted",
            wraplength=850,
            justify="left"
        ).pack(anchor="w", padx=20, pady=(0, 16))

        # FEATURES
        self.make_label(
            about_card, "CORE FEATURES", 10, True, "accent"
        ).pack(anchor="w", padx=20, pady=(0, 8))

        features = [
            "Password strength analysis and scoring",
            "Common password and predictable pattern detection",
            "Password entropy estimation",
            "Personalized security recommendations",
            "Cryptographically secure password generation",
            "Customizable password length and character types",
            "Dark, Light and System appearance modes"
        ]

        for feature in features:
            self.make_label(
                about_card,
                "✓  " + feature,
                10,
                color="text"
            ).pack(anchor="w", padx=25, pady=3)

        # TECHNOLOGY
        self.make_label(
            about_card, "BUILT WITH", 10, True, "accent"
        ).pack(anchor="w", padx=20, pady=(17, 8))

        self.make_label(
            about_card,
            "Python  •  CustomTkinter  •  Pytest",
            11, True
        ).pack(anchor="w", padx=20, pady=(0, 15))

        # PROJECT INFORMATION
        info_frame = ctk.CTkFrame(
            about_card,
            fg_color=self.color("card_alt"),
            corner_radius=10
        )
        info_frame.pack(fill="x", padx=20, pady=(0, 18))

        self.make_label(
            info_frame,
            f"Version  {APP_VERSION}",
            11, True
        ).pack(anchor="w", padx=15, pady=(12, 4))

        self.make_label(
            info_frame,
            "Developed as a Computer Science Student project.",
            10, color="muted"
        ).pack(anchor="w", padx=15, pady=(0, 4))

        self.make_label(
            info_frame,
            "© 2026 SENTINEL",
            9, color="muted"
        ).pack(anchor="w", padx=15, pady=(0, 12))






# RUN APPLICATION

if __name__ == "__main__":
    app = SentinelApp()
    app.mainloop()
