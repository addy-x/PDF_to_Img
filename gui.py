import customtkinter as ctk
from tkinter import filedialog, messagebox
import json
import os
import threading
from converter import PDFConverter

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("PDF to Image Converter (PDF-Picasso)")
        self.geometry("600x550")
        
        # UI state
        self.config_path = os.path.join("config", "settings.json")
        self.converter = PDFConverter(log_callback=self.add_log, progress_callback=self.update_progress)
        
        self.setup_ui()
        self.load_config()

    def setup_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(5, weight=1)

        # Target PDF Path
        self.target_frame = ctk.CTkFrame(self)
        self.target_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.target_frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(self.target_frame, text="Target PDF/Dir:").grid(row=0, column=0, padx=10, pady=10)
        self.target_entry = ctk.CTkEntry(self.target_frame)
        self.target_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        self.target_file_btn = ctk.CTkButton(self.target_frame, text="파일", width=40, command=self.browse_pdf)
        self.target_file_btn.grid(row=0, column=2, padx=(5, 2), pady=10)
        self.target_dir_btn = ctk.CTkButton(self.target_frame, text="폴더", width=40, command=self.browse_target_dir)
        self.target_dir_btn.grid(row=0, column=3, padx=(2, 10), pady=10)

        # Output Dir Path
        self.output_frame = ctk.CTkFrame(self)
        self.output_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.output_frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(self.output_frame, text="Output Dir:").grid(row=0, column=0, padx=10, pady=10)
        self.output_entry = ctk.CTkEntry(self.output_frame)
        self.output_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        self.output_btn = ctk.CTkButton(self.output_frame, text="찾아보기", width=80, command=self.browse_output)
        self.output_btn.grid(row=0, column=2, padx=10, pady=10)

        # Format & DPI
        self.opt_frame = ctk.CTkFrame(self)
        self.opt_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        
        ctk.CTkLabel(self.opt_frame, text="Format:").grid(row=0, column=0, padx=10, pady=10)
        self.format_var = ctk.StringVar(value="JPG")
        self.format_menu = ctk.CTkOptionMenu(self.opt_frame, values=["JPG", "PNG", "GIF", "BMP"], variable=self.format_var)
        self.format_menu.grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(self.opt_frame, text="DPI:").grid(row=0, column=2, padx=10, pady=10)
        self.dpi_entry = ctk.CTkEntry(self.opt_frame, width=60)
        self.dpi_entry.insert(0, "300")
        self.dpi_entry.grid(row=0, column=3, padx=10, pady=10)

        # Progress
        self.progress_bar = ctk.CTkProgressBar(self)
        self.progress_bar.grid(row=3, column=0, padx=20, pady=10, sticky="ew")
        self.progress_bar.set(0)

        # Start Button
        self.start_btn = ctk.CTkButton(self, text="변환 시작", command=self.start_conversion)
        self.start_btn.grid(row=4, column=0, padx=20, pady=10, sticky="ew")

        # Log
        self.log_text = ctk.CTkTextbox(self, height=150)
        self.log_text.grid(row=5, column=0, padx=20, pady=(10, 20), sticky="nsew")

    def browse_pdf(self):
        path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
        if path:
            self.target_entry.delete(0, "end")
            self.target_entry.insert(0, path)
            self.save_config()

    def browse_target_dir(self):
        path = filedialog.askdirectory()
        if path:
            self.target_entry.delete(0, "end")
            self.target_entry.insert(0, path)
            self.save_config()

    def browse_output(self):
        path = filedialog.askdirectory()
        if path:
            self.output_entry.delete(0, "end")
            self.output_entry.insert(0, path)
            self.save_config()

    def add_log(self, message: str):
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")

    def update_progress(self, value: float):
        self.progress_bar.set(value)

    def load_config(self):
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    config = json.load(f)
                    self.target_entry.insert(0, config.get("target_path", ""))
                    self.output_entry.insert(0, config.get("output_path", ""))
                    self.format_var.set(config.get("format", "JPG"))
                    self.dpi_entry.delete(0, "end")
                    self.dpi_entry.insert(0, str(config.get("dpi", "300")))
            except Exception as e:
                self.add_log(f"Config load error: {e}")

    def save_config(self):
        config = {
            "target_path": self.target_entry.get(),
            "output_path": self.output_entry.get(),
            "format": self.format_var.get(),
            "dpi": self.dpi_entry.get()
        }
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4)

    def start_conversion(self):
        pdf_path = self.target_entry.get()
        output_dir = self.output_entry.get()
        fmt = self.format_var.get()
        
        try:
            dpi = int(self.dpi_entry.get())
        except ValueError:
            messagebox.showerror("Error", "DPI must be a number.")
            return

        if not pdf_path or not os.path.exists(pdf_path):
            messagebox.showerror("Error", "Please select a valid PDF file.")
            return

        if not output_dir:
            messagebox.showerror("Error", "Please select an output directory.")
            return

        self.save_config()
        self.start_btn.configure(state="disabled")
        self.progress_bar.set(0)
        
        # Run in thread
        thread = threading.Thread(target=self.run_conversion, args=(pdf_path, output_dir, fmt, dpi), daemon=True)
        thread.start()

    def run_conversion(self, pdf_path, output_dir, fmt, dpi):
        try:
            self.converter.convert(pdf_path, output_dir, fmt, dpi)
        except Exception as e:
            # Error is already logged by converter
            pass
        finally:
            self.start_btn.configure(state="normal")
