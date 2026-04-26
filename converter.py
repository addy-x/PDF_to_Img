import fitz  # PyMuPDF
import os
from typing import Callable, Optional

class PDFConverter:
    def __init__(self, log_callback: Optional[Callable[[str], None]] = None, 
                 progress_callback: Optional[Callable[[float], None]] = None):
        self.log_callback = log_callback
        self.progress_callback = progress_callback
        self._is_cancelled = False

    def log(self, message: str):
        if self.log_callback:
            self.log_callback(message)

    def update_progress(self, value: float):
        if self.progress_callback:
            self.progress_callback(value)

    def cancel(self):
        self._is_cancelled = True

    def convert(self, source_path: str, output_dir: str, fmt: str, dpi: int = 300):
        self._is_cancelled = False
        try:
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)

            if os.path.isdir(source_path):
                pdf_files = [f for f in os.listdir(source_path) if f.lower().endswith('.pdf')]
                if not pdf_files:
                    self.log("No PDF files found in the directory.")
                    return
                
                total_files = len(pdf_files)
                for idx, pdf_file in enumerate(pdf_files):
                    if self._is_cancelled: break
                    full_path = os.path.join(source_path, pdf_file)
                    self.log(f"Processing file {idx+1}/{total_files}: {pdf_file}")
                    self._convert_single_pdf(full_path, output_dir, fmt, dpi, is_batch=True, batch_progress=(idx/total_files, (idx+1)/total_files))
            else:
                self._convert_single_pdf(source_path, output_dir, fmt, dpi)

            if not self._is_cancelled:
                self.log("Conversion completed successfully.")
            
        except Exception as e:
            self.log(f"Error during conversion: {str(e)}")
            raise e

    def _convert_single_pdf(self, pdf_path: str, output_dir: str, fmt: str, dpi: int, is_batch=False, batch_progress=(0, 1)):
        doc = fitz.open(pdf_path)
        total_pages = len(doc)
        base_filename = os.path.splitext(os.path.basename(pdf_path))[0]

        start_prog, end_prog = batch_progress

        for i in range(total_pages):
            if self._is_cancelled:
                self.log("Conversion cancelled by user.")
                break

            page = doc.load_page(i)
            mat = fitz.Matrix(dpi / 72, dpi / 72)
            pix = page.get_pixmap(matrix=mat)
            
            output_filename = f"{base_filename}_{i+1:02d}.{fmt.lower().replace('.', '')}"
            output_path = os.path.join(output_dir, output_filename)
            
            pix.save(output_path)
            
            # self.log(f"Converted: {output_filename}")
            if not is_batch:
                self.update_progress((i + 1) / total_pages)
            else:
                current_prog = start_prog + (end_prog - start_prog) * ((i + 1) / total_pages)
                self.update_progress(current_prog)

        doc.close()
