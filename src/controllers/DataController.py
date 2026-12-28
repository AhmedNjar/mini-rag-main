import os

from models import ResponseEnums

from .BaseController import BaseController
from .ProjectController import ProjectController
from fastapi import UploadFile
import re

class DataController(BaseController):
    def __init__(self):
        super().__init__()

    def validate_uploaded_file(self, file: UploadFile):

        if not file:
            return False, ResponseEnums.NO_FILE_PROVIDED.value
        if not file.content_type in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseEnums.INVALID_FILE_TYPE.value

        if file.size > self.app_settings.FILE_MAX_SIZE:
            return False, ResponseEnums.FILE_SIZE_EXCEEDS_LIMIT.value

        return True, ResponseEnums.FILE_IS_VALID_AND_MEETS_THE_REQUIREMENTS.value

    def generate_unique_filepath(self, original_filename: str, project_id: str) -> str:
        """
        Generate a unique filepath based on the original filename.
        """
        random_key = self.generate_random_string(length=8)
        project_dir_path = ProjectController().get_project_path(project_id)

        cleaned_filename = self.get_clean_filename(original_filename)

        new_file_path = os.path.join(
            project_dir_path, 
            random_key + "_" + cleaned_filename
        )

        while os.path.exists(new_file_path):
            random_key = self.generate_random_string(length=8)
            new_file_path = os.path.join(
                project_dir_path, 
                random_key + "_" + cleaned_filename
            )
        
        return new_file_path, random_key + "_" + cleaned_filename

    def get_clean_filename(self, filename: str) -> str:
        """
        Clean the filename by removing any unwanted characters.
        """
        cleaned_filename = re.sub(r'[^a-zA-Z0-9_.-]', '_', filename.strip())

        cleaned_filename = cleaned_filename.replace(' ', '_')

        return cleaned_filename