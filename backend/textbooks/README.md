# Textbook PDF Ingestion Guide

This directory is for storing textbook PDFs that will be ingested into the AI Tutor's RAG (Retrieval-Augmented Generation) system.

## Directory Structure

Organize your PDFs following this structure:

```
backend/textbooks/
├── CBSE/
│   ├── 9/
│   │   ├── Mathematics/
│   │   │   └── ncert_math_9.pdf
│   │   ├── Science/
│   │   └── English/
│   ├── 10/
│   ├── 11/
│   └── 12/
├── ICSE/
│   └── ...
├── Maharashtra/
│   └── ...
└── UP_Board/
    └── ...
```

## How to Ingest PDFs

### Option 1: Single PDF

```bash
cd /Users/surabhi.mishra/RiderProjects/AITutor

# Ingest a single PDF
/Users/surabhi.mishra/RiderProjects/AITutor/rag/venv/bin/python3 backend/ingest_pdf.py \
  --pdf backend/textbooks/CBSE/10/Mathematics/ncert_math_10.pdf \
  --board CBSE \
  --grade 10 \
  --subject Mathematics
```

### Option 2: Batch Process All PDFs

```bash
# Process all PDFs in the textbooks directory
/Users/surabhi.mishra/RiderProjects/AITutor/rag/venv/bin/python3 backend/ingest_pdf.py --batch
```

## What the Script Does

1. **Extracts Text**: Reads all pages from the PDF
2. **Detects Chapters**: Automatically identifies chapter names from headings
3. **Chunks Content**: Splits text into ~1000 character chunks with overlap
4. **Stores Embeddings**: Saves to ChromaDB with metadata:
   - Board (CBSE, ICSE, etc.)
   - Grade (9-12)
   - Subject
   - Chapter name
   - Page number

## Where to Get Textbooks

### NCERT (CBSE)
- Official site: https://ncert.nic.in/textbook.php
- Download PDFs for free

### Maharashtra State Board
- Official site: https://ebalbharati.in/
- Download Balbharati textbooks

### ICSE
- Check with your school or official CISCE resources

## Tips

1. **File Naming**: Use descriptive names like `ncert_math_10.pdf` or `balbharati_physics_12.pdf`
2. **Quality**: Ensure PDFs are text-based (not scanned images) for best extraction
3. **Size**: The script handles large PDFs, but processing may take time
4. **Verification**: After ingestion, test the AI tutor to verify content is retrievable

## Example Workflow

```bash
# 1. Download NCERT Math Class 10 PDF
# 2. Place it in: backend/textbooks/CBSE/10/Mathematics/

# 3. Ingest it
/Users/surabhi.mishra/RiderProjects/AITutor/rag/venv/bin/python3 backend/ingest_pdf.py \
  --pdf backend/textbooks/CBSE/10/Mathematics/ncert_math_10.pdf \
  --board CBSE \
  --grade 10 \
  --subject Mathematics

# 4. Test in the app
# - Select CBSE, Grade 10, Mathematics
# - Ask: "Explain quadratic equations"
# - The AI should now use actual textbook content!
```

## Troubleshooting

**"No text extracted"**: PDF might be image-based. Use OCR tools to convert first.

**"Module not found"**: Install dependencies:
```bash
/Users/surabhi.mishra/RiderProjects/AITutor/rag/venv/bin/pip install PyPDF2
```

**Slow processing**: Large PDFs take time. Be patient or split into smaller files.

## Advanced: Custom Chapter Names

If auto-detection fails, specify chapter manually:

```bash
/Users/surabhi.mishra/RiderProjects/AITutor/rag/venv/bin/python3 backend/ingest_pdf.py \
  --pdf path/to/textbook.pdf \
  --board CBSE \
  --grade 10 \
  --subject Mathematics \
  --chapter "Quadratic Equations"
```
