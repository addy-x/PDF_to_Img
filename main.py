from gui import App
import customtkinter as ctk

def main():
    # Set appearance mode and color theme
    ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
    ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()

