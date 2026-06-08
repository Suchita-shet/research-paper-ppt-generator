"""
PDF text extraction module for Research Paper PPT Generator.
Handles extraction of text from PDF files.
"""

import PyPDF2
import io


def extract_text_from_pdf(pdf_file) -> str:
    """
    Extract text from a PDF file, ignoring empty pages.
    
    Args:
        pdf_file: File object or path to PDF file
        
    Returns:
        str: Extracted text from the PDF
        
    Raises:
        Exception: If PDF reading or text extraction fails
    """
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        extracted_text = ""
        pages_processed = 0
        empty_pages = 0
        
        # Extract text from each page
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            page_text = page.extract_text().strip()
            
            # Ignore empty pages
            if page_text:
                extracted_text += f"\n--- Page {page_num + 1} ---\n"
                extracted_text += page_text
                pages_processed += 1
            else:
                empty_pages += 1
        
        if pages_processed == 0:
            raise Exception("No text content found in PDF. File may be empty or contain only images.")
        
        return extracted_text.strip()
    
    except Exception as e:
        raise Exception(f"Error extracting PDF text: {str(e)}")


def extract_text_from_pdf_with_limit(pdf_file, max_pages: int = 10) -> str:
    """
    Extract text from a PDF file with a page limit, ignoring empty pages.
    
    Args:
        pdf_file: File object or path to PDF file
        max_pages: Maximum number of pages to extract (default: 10)
        
    Returns:
        str: Extracted text from the PDF (limited to max_pages)
        
    Raises:
        Exception: If PDF reading or text extraction fails
    """
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        extracted_text = ""
        pages_processed = 0
        empty_pages = 0
        page_num = 0
        
        # Extract text from each page up to max_pages
        while page_num < len(pdf_reader.pages) and pages_processed < max_pages:
            page = pdf_reader.pages[page_num]
            page_text = page.extract_text().strip()
            
            # Ignore empty pages but count them
            if page_text:
                extracted_text += f"\n--- Page {page_num + 1} ---\n"
                extracted_text += page_text
                pages_processed += 1
            else:
                empty_pages += 1
            
            page_num += 1
        
        if pages_processed == 0:
            raise Exception("No text content found in PDF. File may be empty or contain only images.")
        
        return extracted_text.strip()
    
    except Exception as e:
        raise Exception(f"Error extracting PDF text: {str(e)}")
