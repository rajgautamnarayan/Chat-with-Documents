from pptx import Presentation

def load_pptx(file_path):
    """
    Extracts text from a PPTX file, slide-wise.
    Returns: list of dicts -> [{"page": 1, "text": "..."}, ...]
    "page" here represents the slide number.
    """
    prs = Presentation(file_path)
    slides_data = []

    for slide_num, slide in enumerate(prs.slides, start=1):
        texts = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    line = "".join(run.text for run in paragraph.runs)
                    if line.strip():
                        texts.append(line.strip())

        slide_text = "\n".join(texts)
        if slide_text.strip():
            slides_data.append({
                "page": slide_num,
                "text": slide_text
            })

    return slides_data