def summarize_pdf_content(pdf_text: str) -> str:
    """
    Core function to summarize PDF text
    Used by the tool wrapper
    
    Args:
        pdf_text: Extracted text from PDF
        
    Returns:
        Summary instructions for the LLM
    """
    if not pdf_text or len(pdf_text.strip()) < 50:
        return "The PDF appears to be empty or contains insufficient text."
    
    # Return the text with instructions - let the LLM do the summarization
    # Limit to avoid token issues
    max_chars = 12000
    limited_text = pdf_text[:max_chars] if len(pdf_text) > max_chars else pdf_text
    
    return f"""PDF Content to Summarize:

{limited_text}

{"... (PDF truncated due to length)" if len(pdf_text) > max_chars else ""}

Please provide a comprehensive summary covering the main points, topics, and key information from this PDF."""
