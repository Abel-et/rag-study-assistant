from pathlib import Path
from pptx import Presentation


def load_pptx(file_path: str)-> list[dict]:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f'File {file_path} does not exist')
    if path.suffix.lower() != '.pptx':
        raise ValueError(f'File {file_path} is not a .pptx file')

    presentation = Presentation(str(path))
    print(type(presentation),"presentation")
    documents= []
    for slide_number, slide in enumerate( presentation.slides, start=1):
        slide_text = []

        for shape in slide.shapes:
            if shape.has_text_frame:
                text = shape.text.strip()


                if text:
                    slide_text.append(text)
            if shape.has_table:
                for row in shape.table.rows:
                    row_text = [
                        cell.text.strip()
                        for cell in row.cells if cell.text.strip()
                    ]
                    if row_text:
                        slide_text.append("| ".join(row_text))
        extracted_text = "\n".join(slide_text)
        if not extracted_text.strip():
            continue

        documents.append({
            'text': extracted_text,
            "metadata": {
                'source': path.name,
                'file_type': 'pptx',
                'slide': slide_number
            },

        })
    return documents

