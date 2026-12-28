from .BaseController import BaseController
from .ProjectController import ProjectController
from langchain_community.document_loaders import TextLoader
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from models import ProcessingEnums

class ProcessController(BaseController):
    def __init__(self, project_id: str):
        super().__init__()
        self.project_id = project_id
        self.project_path = ProjectController().get_project_path(project_id)

    def get_file_extension(self, file_id: str) -> str:
        """
        Get the file extension from the file ID.
        """
        # Implementation for getting file extension
        return os.path.splitext(file_id)[1][1:]  # Returns the extension without the dot

    def get_file_loader(self, file_id: str):
        """
        Get the appropriate file loader based on the file extension.
        """
        file_path = os.path.join(self.project_path, file_id)

        file_extension = self.get_file_extension(file_id)
        if file_extension == ProcessingEnums.TXT.value:
            return TextLoader(file_path, encoding='utf-8')
        elif file_extension == ProcessingEnums.PDF.value:
            return PyMuPDFLoader(file_path)
        else:
            return None  # Unsupported file type

    def get_file_content(self, file_id: str):
        """
        Get the content of the file using the appropriate loader.
        """
        loader = self.get_file_loader(file_id)
        if loader:
            return loader.load()
        else:
            raise ValueError(f"Unsupported file type for file ID: {file_id}")

    def process_file_content(self, file_id: str, file_content: list, 
                             chunk_size: int = 100, chunk_overlap: int = 20):
        """
        Process the content of the file by splitting it into chunks.
        """
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size, 
            chunk_overlap=chunk_overlap,
            length_function=len
        )

        file_content_texts = [doc.page_content for doc in file_content]

        file_content_metadata = [doc.metadata for doc in file_content]

        chunks = text_splitter.create_documents(
            file_content_texts, 
            file_content_metadata
        )

        return chunks