import os
import glob
from pypdf import PdfReader

pdf_dir = r"C:\Users\Yusuf Eren\Downloads\f04c785e-0690-478b-85c2-abfdfeafe050\Tarih Ders Notları_BaharDonemi\2020-2021 BAHAR  yarıyılı A.İ.İ.T.DERS SLAYTLARI"
output_file = r"C:\Users\Yusuf Eren\.gemini\antigravity\scratch\eruzem-inkilap-quiz\extracted_text.txt"

# Make sure output directory exists
os.makedirs(os.path.dirname(output_file), exist_ok=True)

pdf_files = sorted(glob.glob(os.path.join(pdf_dir, "*.pdf")))

with open(output_file, "w", encoding="utf-8") as out:
    for pdf_path in pdf_files:
        filename = os.path.basename(pdf_path)
        out.write(f"\n{'='*20}\nFILE: {filename}\n{'='*20}\n")
        print(f"Extracting {filename}...")
        try:
            reader = PdfReader(pdf_path)
            for idx, page in enumerate(reader.pages):
                text = page.extract_text()
                out.write(f"--- Page {idx+1} ---\n")
                if text:
                    out.write(text + "\n")
                else:
                    out.write("[No text found / Image page]\n")
        except Exception as e:
            out.write(f"Error reading PDF: {str(e)}\n")

print("Finished extraction.")
