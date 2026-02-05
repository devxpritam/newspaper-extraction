# 📰 Newspaper Data Extraction Pipeline

##  Objective
This project is a **modular data extraction pipeline** I built to process newspaper PDF files and extract structured information such as headlines, article content, and layout metadata. It supports both **text-based PDFs** and **scanned image PDFs** using OCR when necessary.

---

##  Pipeline Architecture
The pipeline is organized into independent modules for clarity and reusability:

1. **Extractor** – Uses pdfplumber to extract text and layout information. If the text is missing, an **OCR fallback** with Tesseract is applied.  
2. **Processor** – Detects individual articles using **layout and font-size heuristics**.  
3. **Cleaner** – Removes unwanted characters, formatting noise, and other artifacts.  
4. **Validator** – Ensures the extracted data is structured and consistent.  
5. **Output** – Saves extracted articles into **JSON format** with relevant metadata.  

---

##  OCR Handling
Many newspaper PDFs are image-based and do not contain embedded text. To handle this:

- **Tesseract OCR** is used as a fallback when text extraction fails.  
- Extraction quality depends on **image resolution** and **scan clarity**.  
- The pipeline continues processing even if some pages have poor quality.  
- I tested the pipeline on multiple newspaper PDFs. Most files worked fine, but some provided PDFs had unusual layouts or low-quality scans, which required extra handling.

---

##  Technologies Used
- Python  
- pdfplumber  
- pytesseract  
- pdf2image  
- Pillow  
- JSON  

---

##  Challenges Faced
- **Multi-column layouts** made it difficult to identify article boundaries.  
- Handling **scanned images** required integrating OCR with fallback logic.  
- Some PDFs did not extract properly due to unusual formatting, even though the pipeline works on other files.  
- Maintaining robustness and accuracy across different newspaper formats required careful handling.

---

##  Output
The pipeline produces structured **JSON output** containing:

- Source file name  
- Page number  
- Headline  
- Article content  
- Layout metadata (e.g., font size, position, column information)  
