from pathlib import Path
import subprocess
import tempfile


from pptx import Presentation

def load_ppt(file_path: str) -> list[dict]:
    path = Path(file_path)


    if not path.exists():
        raise FileNotFoundError(f"File {file_path} does not exist")
    if path.suffix != ".ppt":
        raise ValueError(f"File {file_path} is not a .ppt file")


    documents = []

    with tempfile.TemporaryDirectory() as temp_dir:
        output_dir = Path(temp_dir)


        result = subprocess.run([
            "libreoffice",
            "--headless",
            '--convert-to',
            'pptx',
            '--outdir',
            str(output_dir),
            str(path),
        ],
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode != 0:
            raise RuntimeError(
                f' PowerPoint conversion failed : {result.stderr}'
            )
        converted_file = output_dir / f'{path.stem}.pptx'

        if not converted_file.exists():
            raise RuntimeError(
                f" Converted pptx was not created."
                f"LibreOffice output: {result.stdout}"
            )
        presentation = Presentation(str(converted_file))

        for slide_number , slide in enumerate(presentation.slides, start=1  ):
            slide_text = []

            for shape in slide.shapes:
                if shape.has_text_frame:
                    text = shape.text.strip()
                    if text:
                        slide_text.append(text)
                if shape.has_table:
                    for row in shape.table.rows:
                        row_text = [
                                cell.text for cell in row.cells if cell.text.strip()
                            ]
                        if row_text:
                            slide_text.append("|". join(row_text))
            extracted_text = " \n".join(slide_text)

            documents.append(
                    {
                        "text": extracted_text,
                        "metadata":{
                            "source": path.name,
                            "file_type":"ppt",
                            "slide": slide_number
                        }
                    }
                )
        return documents


