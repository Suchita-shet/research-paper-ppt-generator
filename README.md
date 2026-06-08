# Research Paper PPT Generator

A Streamlit application that converts research papers into professional PowerPoint presentations using AI analysis.

## Features

- 📄 **PDF Upload**: Upload any research paper in PDF format
- 🤖 **AI Analysis**: Powered by Google Gemini API for intelligent paper analysis
- 📊 **Automatic Content Extraction**:
  - Paper Summary (short, medium, or long)
  - Key Points extraction
  - Methodology details
  - Results and Conclusions
- 🎨 **Professional Presentations**: Auto-generated PowerPoint slides with organized content
- 📥 **Easy Download**: Download the generated presentation as PPTX file

## Project Structure

```
Research_Paper_PPT_Generator/
├── app.py                 # Main Streamlit application
├── pdf_extractor.py       # PDF text extraction module
├── ai_analyzer.py         # AI analysis using Gemini API
├── ppt_generator.py       # PowerPoint presentation generator
├── requirements.txt       # Project dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key (free from https://aistudio.google.com/app/apikey)

### Setup Steps

1. Clone or create the project directory:
```bash
cd Research_Paper_PPT_Generator
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file based on `.env.example`:
```bash
cp .env.example .env
```

5. Add your Gemini API key to the `.env` file:
```
GEMINI_API_KEY=your_actual_api_key_here
```

## Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Step-by-step Guide

1. **Enter API Key**: Provide your Gemini API key in the sidebar
2. **Upload PDF**: Choose your research paper PDF file
3. **Configure Settings**:
   - Select summary length (short, medium, long)
   - Set maximum pages to extract
4. **Review Analysis**: Check the extracted summary, key points, methodology, and results
5. **Generate Presentation**: Click the "Generate PowerPoint" button
6. **Download**: Download the generated PPTX file

## Dependencies

- `streamlit` - Web app framework
- `PyPDF2` - PDF text extraction
- `google-generativeai` - Gemini API integration
- `python-pptx` - PowerPoint generation
- `python-dotenv` - Environment variable management

## API Key Setup

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API key"
3. Copy your API key
4. Paste it in the Streamlit sidebar or add to `.env` file

## Module Details

### `pdf_extractor.py`
Handles PDF text extraction:
- `extract_text_from_pdf()` - Extract all text from PDF
- `extract_text_from_pdf_with_limit()` - Extract with page limit

### `ai_analyzer.py`
Analyzes papers using Gemini API:
- `extract_key_points()` - Extract key findings
- `generate_summary()` - Create paper summary
- `extract_methodology()` - Extract research methodology
- `extract_results_and_conclusions()` - Extract results

### `ppt_generator.py`
Generates PowerPoint presentations:
- `add_title_slide()` - Add title slide
- `add_content_slide()` - Add content with text/bullets
- `add_summary_slide()` - Add summary
- `add_methodology_slide()` - Add methodology
- `add_results_slide()` - Add results
- `add_conclusion_slide()` - Add conclusion

### `app.py`
Main Streamlit application orchestrating the entire workflow.

## Customization

You can customize the presentation by:
- Modifying slide layouts in `ppt_generator.py`
- Adjusting analysis prompts in `ai_analyzer.py`
- Changing app styling in `app.py`

## Troubleshooting

**API Key Error**: Ensure your Gemini API key is correctly set in the sidebar or `.env` file

**PDF Extraction Issues**: Some PDFs may have text extraction limitations. Try with a different PDF.

**Rate Limiting**: If you hit Gemini API rate limits, wait a moment before trying again.

## Future Enhancements

- [ ] Support for multiple PDF formats
- [ ] Batch processing multiple papers
- [ ] Customizable presentation themes
- [ ] Cloud storage integration
- [ ] Slide editing interface
- [ ] Multiple language support

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please create an issue in the repository.
