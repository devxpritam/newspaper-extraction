# 📰 Newspaper Data Extraction Pipeline

## Objective

This project is a **modular newspaper data extraction pipeline** developed to process newspaper PDF files and extract structured information such as headlines, article content, and layout metadata. The pipeline supports both **text-based PDFs** and **scanned image-based PDFs** using OCR when required.

---

## Pipeline Architecture

The pipeline is divided into independent modules for better maintainability and scalability:

1. **Extractor**

   * Uses `pdfplumber` to extract text and layout information from PDFs.
   * Automatically switches to OCR when embedded text is not available.

2. **Processor**

   * Identifies individual articles using layout structure and font-size heuristics.
   * Handles multi-column newspaper layouts.

3. **Cleaner**

   * Removes unwanted symbols, extra spaces, and formatting noise.
   * Normalizes extracted text for consistency.

4. **Validator**

   * Ensures extracted articles contain required fields.
   * Filters incomplete or noisy outputs.

5. **Output**

   * Saves extracted articles in structured **JSON format**.

---

## OCR Handling

Many real-world newspaper PDFs are scanned images and do not contain selectable text. To address this:

* The pipeline automatically detects missing text.
* **Tesseract OCR** is used as a fallback.
* OCR is applied page-by-page when required.
* Even if OCR is triggered (shown in terminal as *"No text found, using OCR"*), valid JSON output is still generated when text is successfully recognized.

Extraction quality depends on scan clarity and resolution of the input newspaper.

---

## Technologies Used

* Python
* pdfplumber
* pytesseract
* pdf2image
* Pillow
* JSON

---

## Project Structure

```
project/
│
├── data/
│   ├── input/        # Input newspaper PDFs
│   └── output/       # Generated JSON files
│
├── src/
│   ├── extractor.py
│   ├── processor.py
│   ├── cleaner.py
│   └── validator.py
│
└── main.py
```

---

## How to Run

1. Place newspaper PDFs inside:

```
data/input/
```

2. Run the pipeline:

```
python main.py
```

3. Extracted results will be saved in:

```
data/output/
```

---

## Output Format

Each JSON file contains:

* Source file name
* Page number
* Headline
* Article content
* Layout metadata (font size, position, column information)

---

## Challenges Faced

* Detecting article boundaries in multi-column layouts.
* Handling scanned newspapers with no embedded text.
* Maintaining consistency across different newspaper formats.
* Managing OCR variability depending on scan quality.

---

## Notes

Some newspaper PDFs display the message **"No text found, using OCR"** during execution. This is expected behavior for scanned newspapers and does not indicate failure if JSON output is generated successfully.
