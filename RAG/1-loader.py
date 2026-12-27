from langchain_core.documents import Document
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from pathlib import Path

PDF_PATH = Path(__file__).resolve().parents[0]

TRUE_PDF_PATH = PDF_PATH / "aws-scenario-based-interview-answer-key.pdf"

# print(TRUE_PDF_PATH)

loader = PyPDFLoader(TRUE_PDF_PATH)

pages = loader.load()

print(len(pages))
print("1st page content: ", pages[0].page_content)
