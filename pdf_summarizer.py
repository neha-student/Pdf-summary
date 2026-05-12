import PyPDF2
from transformers import pipeline

def extract_text_from_pdf(pdf_path):
    """Extracts text from a given PDF file."""
    text = ""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page_num in range(len(reader.pages)):
                page = reader.pages[page_num]
                text += page.extract_text() + " "
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def summarize_text(text, max_length=150, min_length=30):
    """Summarizes the provided text using Hugging Face's transformers."""
    print("Loading summarization model... (This might take a while on the first run as it downloads the model)")
    # Using a pre-trained model for summarization
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    
    # LLMs typically have a token limit (e.g., 1024 tokens for BART). 
    # For a long PDF, you would want to chunk the text. 
    # Here, we limit the text to ~3000 characters for simplicity.
    text_chunk = text[:3000] 
    
    if not text_chunk.strip():
        return "Not enough text to summarize."
        
    print("Summarizing text...")
    summary = summarizer(text_chunk, max_length=max_length, min_length=min_length, do_sample=False)
    
    return summary[0]['summary_text']

if __name__ == "__main__":
    # TODO: Replace 'sample.pdf' with the path to your actual PDF file
    pdf_file_path = "sample.pdf" 
    
    print(f"Extracting text from '{pdf_file_path}'...")
    pdf_text = extract_text_from_pdf(pdf_file_path)
    
    if pdf_text.strip():
        print("\nText extraction successful. Starting summarization...")
        summary_result = summarize_text(pdf_text)
        print("\n--- Summary ---")
        print(summary_result)
    else:
        print("\nNo text could be extracted. Please make sure the PDF exists and contains readable text (not just images).")
