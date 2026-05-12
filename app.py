import os
import PyPDF2
from flask import Flask, request, jsonify, render_template

# Import sumy for summarization
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

app = Flask(__name__)
# Ensure the backend accepts uploads up to a reasonable limit, e.g. 16MB
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 

LANGUAGE = "english"
SENTENCES_COUNT = 3

def extract_text_from_pdf(pdf_stream):
    """Extracts text from a given PDF file stream."""
    text = ""
    try:
        reader = PyPDF2.PdfReader(pdf_stream)
        for page_num in range(len(reader.pages)):
            page = reader.pages[page_num]
            text += page.extract_text() + " "
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    if 'pdf' not in request.files:
        return jsonify({'error': 'No file part'}), 400
        
    file = request.files['pdf']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    if file and file.filename.endswith('.pdf'):
        try:
            # Extract text
            pdf_text = extract_text_from_pdf(file.stream)
            
            if not pdf_text.strip():
                return jsonify({'error': 'No readable text could be extracted from this PDF.'}), 400
                
            # Initialize Sumy summarizer
            parser = PlaintextParser.from_string(pdf_text, Tokenizer(LANGUAGE))
            stemmer = Stemmer(LANGUAGE)
            summarizer = LsaSummarizer(stemmer)
            summarizer.stop_words = get_stop_words(LANGUAGE)

            # Get summary sentences
            summary_sentences = summarizer(parser.document, SENTENCES_COUNT)
            summary_text = " ".join([str(sentence) for sentence in summary_sentences])
            
            if not summary_text.strip():
                summary_text = "Could not generate a meaningful summary."
                
            # Chunking just for the preview window on the frontend
            text_chunk = pdf_text[:3000]
            
            return jsonify({
                'success': True,
                'summary': summary_text,
                'extracted_preview': text_chunk[:500] + "..." if len(text_chunk) > 500 else text_chunk
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
            
    return jsonify({'error': 'Invalid file type. Please upload a PDF.'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
