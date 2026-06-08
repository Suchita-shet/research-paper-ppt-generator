"""
AI analysis module using Google Gemini API for Research Paper PPT Generator.
Handles analysis of research paper content and generates presentation insights.
"""

import google.generativeai as genai
import os
import json
from dotenv import load_dotenv


load_dotenv()


class PaperAnalyzer:
    """Analyzes research papers using Google Gemini API."""
    
    def __init__(self, api_key: str = None, model_name: str = None, demo_mode: bool = False):
        """
        Initialize the analyzer with Gemini API or demo mode.
        
        Args:
            api_key: Google Gemini API key. If None, uses GEMINI_API_KEY env var.
            model_name: Optional Gemini model name. If None, uses GEMINI_MODEL env var or defaults to gemini-pro.
            demo_mode: If True, loads sample analysis from JSON instead of calling Gemini API.
        """
        self.demo_mode = demo_mode
        self.analysis_data = {}
        self.api_call_count = 0
        
        if not demo_mode:
            if api_key is None:
                api_key = os.getenv("GEMINI_API_KEY")
            
            if not api_key:
                raise ValueError("GEMINI_API_KEY not found in environment variables or arguments")
            
            model_name = model_name or os.getenv("GEMINI_MODEL", "models/gemini-2.0-flash")
            genai.configure(api_key=api_key)
            self.model_name = model_name
            self.model = genai.GenerativeModel(self.model_name)
        else:
            self.model_name = "DEMO_MODE (No API call)"
            self.model = None
    
    def _clean_response_text(self, response_text: str) -> str:
        """Strip Markdown fences and whitespace from model responses."""
        cleaned = response_text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        return cleaned.strip()

    def _load_demo_analysis(self) -> dict:
        """Load sample analysis data from JSON file for demo mode."""
        try:
            demo_file = os.path.join(os.path.dirname(__file__), "sample_analysis.json")
            with open(demo_file, 'r') as f:
                demo_data = json.load(f)
            return demo_data
        except FileNotFoundError:
            raise Exception("sample_analysis.json not found. Please create it in the project root.")
        except json.JSONDecodeError as e:
            raise Exception(f"Error parsing sample_analysis.json: {str(e)}")

    def _ensure_analysis_ready(self) -> dict:
        if not self.analysis_data:
            raise ValueError("Analysis data is not available. Call analyze_paper() first.")
        return self.analysis_data

    def extract_key_points(self, paper_text: str, max_points: int = 10) -> str:
        """Return the key contributions from the last analysis."""
        analysis_data = self._ensure_analysis_ready()
        return analysis_data.get("key_contributions", "Unable to extract key contributions from analysis.")

    def generate_summary(self, paper_text: str, summary_length: str = "medium") -> str:
        """Return the abstract summary from the last analysis."""
        analysis_data = self._ensure_analysis_ready()
        return analysis_data.get("abstract_summary", "Unable to extract abstract summary from analysis.")

    def extract_methodology(self, paper_text: str) -> str:
        """Return methodology from the last analysis."""
        analysis_data = self._ensure_analysis_ready()
        return analysis_data.get("methodology", "Unable to extract methodology from analysis.")

    def extract_results_and_conclusions(self, paper_text: str) -> str:
        """Return combined results and conclusion from the last analysis."""
        analysis_data = self._ensure_analysis_ready()
        results = analysis_data.get("results", "")
        conclusion = analysis_data.get("conclusion", "")
        if results and conclusion:
            return f"{results}\n\n{conclusion}"
        return results or conclusion or "Unable to extract results and conclusions from analysis."

    def analyze_paper(self, paper_text: str) -> dict:
        """Perform analysis using Gemini API or load demo sample. Returns structured JSON analysis."""
        
        # Handle demo mode
        if self.demo_mode:
            print("\n📋 DEMO MODE ENABLED - Loading sample analysis...")
            analysis_data = self._load_demo_analysis()
            print("   ✓ Sample analysis loaded successfully\n")
            self.analysis_data = analysis_data
            return self.analysis_data
        
        prompt = f"""
        Analyze this research paper and return ONLY a valid JSON object with the exact structure shown below.
        Do not include any markdown, commentary, or extra text outside the JSON.

        {{
            "title": "Brief paper title (5-10 words)",
            "abstract_summary": "Concise abstract-style summary (120-150 words)",
            "problem_statement": "Clear problem statement (1-2 sentences)",
            "objectives": "Key objectives and goals (3-4 bullet points)",
            "methodology": "Research methods and approach (3-4 bullet points)",
            "results": "Key findings and results (3-4 bullet points)",
            "conclusion": "Main conclusions drawn (2-3 sentences)",
            "future_scope": "Suggested future research directions (3-4 bullet points)",
            "key_contributions": "Main contributions or innovations (3-5 bullet points)",
            "keywords": ["keyword1", "keyword2", "keyword3", "keyword4", "keyword5"],
            "beginner_explanation": "Simple explanation for a beginner (100-120 words)",
            "difficulty_score": {{"score": 1-10, "justification": "Brief rationale (25-30 words)"}},
            "research_gaps": "Noted research gaps or limitations (3-4 bullet points)",
            "future_opportunities": "Practical future research opportunities (3-4 bullet points)"
        }}

        Paper text:
        {paper_text}
        """

        try:
            self.api_call_count += 1
            print(f"\n🔄 Gemini API Call #{self.api_call_count}")
            print(f"   Model: {self.model_name}")
            print(f"   Sending analysis request...")
            response = self.model.generate_content(prompt)
            print(f"   ✓ API call completed successfully")
            print(f"   Total API calls so far: {self.api_call_count}\n")
            response_text = self._clean_response_text(response.text)
            analysis_data = json.loads(response_text)

            if not isinstance(analysis_data, dict):
                raise ValueError("Gemini response did not return a JSON object.")

            defaults = {
                "title": "Unable to extract title.",
                "abstract_summary": "Unable to extract abstract summary.",
                "problem_statement": "Unable to extract problem statement.",
                "objectives": "Unable to extract objectives.",
                "methodology": "Unable to extract methodology.",
                "results": "Unable to extract results.",
                "conclusion": "Unable to extract conclusion.",
                "future_scope": "Unable to extract future scope.",
                "key_contributions": "Unable to extract key contributions.",
                "keywords": [],
                "beginner_explanation": "Unable to generate beginner explanation.",
                "difficulty_score": {"score": 0, "justification": "Unable to calculate difficulty score."},
                "research_gaps": "Unable to extract research gaps.",
                "future_opportunities": "Unable to extract future opportunities."
            }

            for key, default_value in defaults.items():
                if key not in analysis_data or analysis_data[key] is None:
                    analysis_data[key] = default_value

            self.analysis_data = analysis_data
            return self.analysis_data

        except json.JSONDecodeError as e:
            raise Exception(f"Error parsing JSON response from API: {str(e)}")
        except Exception as e:
            raise Exception(f"Error analyzing paper: {str(e)}")

    def list_available_models(self) -> list:
        """
        List available Gemini models from the Google Generative AI API for debugging.
        
        Returns:
            list: Available model names returned by the API.
        """
        try:
            models = genai.list_models()
            if isinstance(models, dict) and "data" in models:
                return [item.get("name", item) if isinstance(item, dict) else item for item in models["data"]]
            return models
        except Exception as e:
            raise Exception(f"Error listing available Gemini models: {str(e)}")

    def get_beginner_explanation(self, paper_text: str) -> str:
        """
        Provide an ELI5 (Explain Like I'm 5) explanation of the research paper.
        
        Args:
            paper_text: Full text of the research paper
            
        Returns:
            str: Beginner-friendly explanation
        """
        prompt = f"""
        Explain this research paper in simple terms that a beginner without domain knowledge can understand.
        Use everyday language, simple analogies, and avoid technical jargon.
        Keep it to 150-200 words.
        
        Paper text:
        {paper_text}
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            raise Exception(f"Error generating beginner explanation: {str(e)}")
    
    def get_difficulty_score(self, paper_text: str) -> dict:
        """
        Assess the difficulty level of the research paper (1-10).
        
        Args:
            paper_text: Full text of the research paper
            
        Returns:
            dict: Contains score (1-10) and justification
        """
        prompt = f"""
        Assess the difficulty level of this research paper on a scale of 1-10, where:
        1-3: Beginner level (introductory concepts)
        4-6: Intermediate level (standard research)
        7-8: Advanced level (specialized knowledge required)
        9-10: Expert level (cutting-edge research, highly technical)
        
        Return ONLY a valid JSON object with this structure:
        {{
            "score": <number 1-10>,
            "justification": "Brief explanation of why (50 words max)"
        }}
        
        Paper text:
        {paper_text}
        """
        
        try:
            response = self.model.generate_content(prompt)
            response_text = response.text.strip()
            
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.startswith("```"):
                response_text = response_text[3:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            
            response_text = response_text.strip()
            difficulty_data = json.loads(response_text)
            
            return difficulty_data
        except Exception as e:
            raise Exception(f"Error calculating difficulty score: {str(e)}")
    
    def get_key_contributions(self, paper_text: str) -> str:
        """
        Extract the key contributions of the research paper.
        
        Args:
            paper_text: Full text of the research paper
            
        Returns:
            str: Key contributions formatted as bullet points
        """
        prompt = f"""
        List the 3-5 main contributions or innovations of this research paper.
        Format as bullet points.
        Be specific and focus on novel aspects.
        
        Paper text:
        {paper_text}
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            raise Exception(f"Error extracting key contributions: {str(e)}")
    
    def get_research_gaps(self, paper_text: str) -> str:
        """
        Identify research gaps or limitations mentioned in the paper.
        
        Args:
            paper_text: Full text of the research paper
            
        Returns:
            str: Research gaps and limitations
        """
        prompt = f"""
        Identify 3-5 research gaps, limitations, or unresolved questions mentioned in this paper.
        Format as bullet points.
        Include both acknowledged limitations and implied gaps.
        
        Paper text:
        {paper_text}
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            raise Exception(f"Error extracting research gaps: {str(e)}")
    
    def get_future_opportunities(self, paper_text: str) -> str:
        """
        Suggest future research opportunities based on the paper.
        
        Args:
            paper_text: Full text of the research paper
            
        Returns:
            str: Future research opportunities
        """
        prompt = f"""
        Based on this research paper, suggest 3-5 promising directions for future research.
        Format as bullet points.
        Be creative but practical, considering the paper's findings.
        
        Paper text:
        {paper_text}
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            raise Exception(f"Error generating future opportunities: {str(e)}")
