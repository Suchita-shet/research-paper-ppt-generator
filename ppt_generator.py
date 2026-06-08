"""
PowerPoint presentation generator module for Research Paper PPT Generator.
Handles creation of presentation slides from research paper analysis.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os
from datetime import datetime


class PPTGenerator:
    """Generates PowerPoint presentations from research paper analysis."""
    
    def __init__(self):
        """Initialize the PowerPoint generator."""
        self.presentation = Presentation()
        self.presentation.slide_width = Inches(10)
        self.presentation.slide_height = Inches(7.5)
    
    def add_title_slide(self, title: str, subtitle: str = "Research Paper Analysis") -> None:
        """
        Add a title slide to the presentation.
        
        Args:
            title: Title of the presentation
            subtitle: Subtitle of the presentation
        """
        slide_layout = self.presentation.slide_layouts[0]  # Title slide layout
        slide = self.presentation.slides.add_slide(slide_layout)
        
        title_shape = slide.shapes.title
        subtitle_shape = slide.placeholders[1]
        
        title_shape.text = title
        subtitle_shape.text = subtitle
    
    def add_content_slide(self, title: str, content: str, bullet_points: bool = False) -> None:
        """
        Add a content slide with title and text.
        
        Args:
            title: Title of the slide
            content: Content text or list of bullet points
            bullet_points: If True, content is formatted as bullet points
        """
        slide_layout = self.presentation.slide_layouts[1]  # Title and content layout
        slide = self.presentation.slides.add_slide(slide_layout)
        
        title_shape = slide.shapes.title
        body_shape = slide.placeholders[1]
        
        title_shape.text = title
        text_frame = body_shape.text_frame
        text_frame.clear()
        
        if isinstance(content, list):
            content_items = [str(item).strip() for item in content if str(item).strip()]
        else:
            content_items = [line.strip() for line in str(content).split('\n') if line.strip()]

        if bullet_points:
            for i, point in enumerate(content_items):
                if i == 0:
                    p = text_frame.paragraphs[0]
                else:
                    p = text_frame.add_paragraph()
                p.text = point
                p.level = 0
        else:
            text_frame.word_wrap = True
            p = text_frame.paragraphs[0]
            p.text = '\n'.join(content_items) if isinstance(content, list) else str(content)
    
    def add_summary_slide(self, summary: str) -> None:
        """
        Add a summary slide.
        
        Args:
            summary: Summary text to display
        """
        self.add_content_slide("Summary", summary, bullet_points=False)
    
    def add_methodology_slide(self, methodology: str) -> None:
        """
        Add a methodology slide.
        
        Args:
            methodology: Methodology text to display
        """
        self.add_content_slide("Methodology", methodology, bullet_points=False)
    
    def add_results_slide(self, results: str) -> None:
        """
        Add a results and conclusions slide.
        
        Args:
            results: Results and conclusions text to display
        """
        self.add_content_slide("Results & Conclusions", results, bullet_points=False)
    
    def add_key_points_slide(self, key_points: str) -> None:
        """
        Add a key points slide with bullet points.
        
        Args:
            key_points: Key points text (can be formatted with newlines or bullet points)
        """
        if isinstance(key_points, list):
            cleaned_points = [str(point).strip() for point in key_points if str(point).strip()]
        else:
            points = str(key_points).split('\n')
            cleaned_points = [point.strip() for point in points if point.strip() and point.strip() not in ['•', '-', '*']]
        
        self.add_content_slide("Key Points", cleaned_points, bullet_points=True)
    
    def add_conclusion_slide(self, title: str = "Conclusion") -> None:
        """
        Add a conclusion/closing slide.
        
        Args:
            title: Title of the conclusion slide
        """
        slide_layout = self.presentation.slide_layouts[6]  # Blank layout
        slide = self.presentation.slides.add_slide(slide_layout)
        
        left = Inches(1)
        top = Inches(3)
        width = Inches(8)
        height = Inches(1)
        
        text_box = slide.shapes.add_textbox(left, top, width, height)
        text_frame = text_box.text_frame
        text_frame.word_wrap = True
        
        p = text_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(54)
        p.font.bold = True
        p.alignment = PP_ALIGN.CENTER
    
    def save(self, filename: str) -> str:
        """
        Save the presentation to a file.
        
        Args:
            filename: Output filename for the presentation
            
        Returns:
            str: Path to the saved file
        """
        try:
            self.presentation.save(filename)
            return filename
        except Exception as e:
            raise Exception(f"Error saving presentation: {str(e)}")
    
    def get_presentation(self):
        """
        Get the presentation object.
        
        Returns:
            Presentation: The current presentation object
        """
        return self.presentation


def generate_presentation_from_analysis(analysis_data: dict, output_filename: str = None) -> str:
    """
    Generate a professional PowerPoint presentation from research paper analysis.
    
    Args:
        analysis_data: Dictionary with analysis results containing:
            - title: Paper title
            - problem_statement: Problem statement
            - objectives: Research objectives
            - methodology: Research methodology
            - results: Results found
            - conclusion: Conclusions
            - future_scope: Future scope
        output_filename: Optional output filename (default: research_paper_presentation.pptx)
        
    Returns:
        str: Path to the generated PowerPoint file
        
    Raises:
        Exception: If presentation generation fails
    """
    try:
        if output_filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_filename = f"research_paper_presentation_{timestamp}.pptx"
        
        # Create generator instance
        ppt_gen = PPTGenerator()
        
        # Define professional color scheme
        PRIMARY_COLOR = RGBColor(31, 78, 121)  # Professional blue
        SECONDARY_COLOR = RGBColor(192, 0, 0)  # Accent red
        TEXT_COLOR = RGBColor(51, 51, 51)  # Dark gray
        WHITE = RGBColor(255, 255, 255)
        
        # Slide 1: Title Slide
        slide_layout = ppt_gen.presentation.slide_layouts[6]  # Blank layout
        slide = ppt_gen.presentation.slides.add_slide(slide_layout)
        
        # Add background shape
        background = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            0, 0,
            ppt_gen.presentation.slide_width,
            ppt_gen.presentation.slide_height
        )
        background.fill.solid()
        background.fill.fore_color.rgb = PRIMARY_COLOR
        background.line.color.rgb = PRIMARY_COLOR
        
        # Add title
        title_box = slide.shapes.add_textbox(
            Inches(0.5), Inches(2),
            Inches(9), Inches(2)
        )
        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        title_p = title_frame.paragraphs[0]
        title_p.text = analysis_data.get("title", "Research Paper")
        title_p.font.size = Pt(54)
        title_p.font.bold = True
        title_p.font.color.rgb = WHITE
        title_p.alignment = PP_ALIGN.CENTER
        
        # Add subtitle
        subtitle_box = slide.shapes.add_textbox(
            Inches(0.5), Inches(4.5),
            Inches(9), Inches(1.5)
        )
        subtitle_frame = subtitle_box.text_frame
        subtitle_frame.word_wrap = True
        subtitle_p = subtitle_frame.paragraphs[0]
        subtitle_p.text = "Research Paper Analysis"
        subtitle_p.font.size = Pt(32)
        subtitle_p.font.color.rgb = SECONDARY_COLOR
        subtitle_p.alignment = PP_ALIGN.CENTER
        
        # Add speaker notes to title slide
        notes_slide = slide.notes_slide
        text_frame = notes_slide.notes_text_frame
        difficulty_score = analysis_data.get('difficulty_score', {})
        score_value = difficulty_score.get('score', 'N/A') if isinstance(difficulty_score, dict) else 'N/A'
        text_frame.text = f"Title: {analysis_data.get('title', 'Research Paper')}\n\nDifficulty Level: {score_value}/10\n\nBegin by introducing the paper title and providing context about the research area."
        
        # Helper function to add content slide
        def add_professional_slide(title: str, content: str, is_bullet: bool = True, speaker_notes: str = ""):
            """Add a professional formatted content slide with optional speaker notes."""
            slide_layout = ppt_gen.presentation.slide_layouts[6]  # Blank layout
            slide = ppt_gen.presentation.slides.add_slide(slide_layout)
            
            # Add header bar
            header = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE,
                0, 0,
                ppt_gen.presentation.slide_width,
                Inches(1)
            )
            header.fill.solid()
            header.fill.fore_color.rgb = PRIMARY_COLOR
            header.line.color.rgb = PRIMARY_COLOR
            
            # Add title in header
            title_box = slide.shapes.add_textbox(
                Inches(0.5), Inches(0.2),
                Inches(9), Inches(0.7)
            )
            title_frame = title_box.text_frame
            title_frame.word_wrap = False
            title_p = title_frame.paragraphs[0]
            title_p.text = title
            title_p.font.size = Pt(40)
            title_p.font.bold = True
            title_p.font.color.rgb = WHITE
            title_p.alignment = PP_ALIGN.LEFT
            
            # Add content box
            content_box = slide.shapes.add_textbox(
                Inches(0.75), Inches(1.3),
                Inches(8.5), Inches(5.7)
            )
            content_frame = content_box.text_frame
            content_frame.word_wrap = True
            
            if isinstance(content, list):
                lines = [str(item).strip() for item in content if str(item).strip()]
            else:
                lines = [line.strip() for line in str(content).split('\n') if line.strip()]

            if is_bullet:
                # Process content as bullet points
                for i, line in enumerate(lines):
                    if line and line[0] in ['•', '-', '*']:
                        line = line[1:].strip()
                    
                    if line:
                        if i == 0:
                            p = content_frame.paragraphs[0]
                        else:
                            p = content_frame.add_paragraph()
                        p.text = line
                        p.level = 0
                        p.font.size = Pt(18)
                        p.font.color.rgb = TEXT_COLOR
                        p.space_before = Pt(6)
                        p.space_after = Pt(6)
            else:
                # Process as regular text
                p = content_frame.paragraphs[0]
                p.text = '\n\n'.join(lines) if isinstance(content, list) else str(content)
                p.font.size = Pt(18)
                p.font.color.rgb = TEXT_COLOR
                p.line_spacing = 1.5
            
            # Add accent line
            line = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE,
                Inches(0.5), Inches(1.15),
                Inches(1), Inches(0.05)
            )
            line.fill.solid()
            line.fill.fore_color.rgb = SECONDARY_COLOR
            line.line.color.rgb = SECONDARY_COLOR
            
            # Add speaker notes if provided
            if speaker_notes:
                notes_slide = slide.notes_slide
                text_frame = notes_slide.notes_text_frame
                text_frame.text = speaker_notes
        
        # Slide 2: Problem Statement
        add_professional_slide(
            "Problem Statement",
            analysis_data.get("problem_statement", ""),
            is_bullet=False,
            speaker_notes=f"Speaker Notes:\n{analysis_data.get('beginner_explanation', 'Explain the problem in simple terms.')}"
        )
        
        # Slide 3: Objectives
        add_professional_slide(
            "Objectives",
            analysis_data.get("objectives", ""),
            is_bullet=True,
            speaker_notes="Speaker Notes:\nHighlight what the researchers aimed to accomplish. Focus on the main goals and why they matter."
        )
        
        # Slide 4: Methodology
        add_professional_slide(
            "Methodology",
            analysis_data.get("methodology", ""),
            is_bullet=True,
            speaker_notes="Speaker Notes:\nExplain the research approach and methods used. Discuss why these methods were chosen."
        )
        
        # Slide 5: Results
        add_professional_slide(
            "Results",
            analysis_data.get("results", ""),
            is_bullet=True,
            speaker_notes="Speaker Notes:\nPresent the key findings. Highlight the most important discoveries and their significance."
        )
        
        # Slide 6: Conclusion
        add_professional_slide(
            "Conclusion",
            analysis_data.get("conclusion", ""),
            is_bullet=False,
            speaker_notes="Speaker Notes:\nSummarize the main conclusions. Discuss the implications and impact of the research."
        )
        
        # Slide 7: Future Scope
        add_professional_slide(
            "Future Scope",
            analysis_data.get("future_scope", ""),
            is_bullet=True,
            speaker_notes="Speaker Notes:\nDiscuss potential directions for future research. Mention gaps that could be addressed."
        )
        
        # Optional slides for enhanced analysis
        if analysis_data.get("key_contributions"):
            add_professional_slide(
                "Key Contributions",
                analysis_data.get("key_contributions", ""),
                is_bullet=True,
                speaker_notes="Speaker Notes:\nHighlight the novel contributions of this research. Explain how this work advances the field."
            )
        
        if analysis_data.get("research_gaps"):
            add_professional_slide(
                "Research Gaps",
                analysis_data.get("research_gaps", ""),
                is_bullet=True,
                speaker_notes="Speaker Notes:\nDiscuss limitations and unresolved questions. Be objective about what's not addressed."
            )
        
        if analysis_data.get("future_opportunities"):
            add_professional_slide(
                "Future Opportunities",
                analysis_data.get("future_opportunities", ""),
                is_bullet=True,
                speaker_notes="Speaker Notes:\nSuggest promising research directions. Connect these to industry applications if relevant."
            )
        
        # Save presentation
        output_path = os.path.abspath(output_filename)
        ppt_gen.save(output_path)
        
        return output_path
    
    except Exception as e:
        raise Exception(f"Error generating presentation from analysis: {str(e)}")
