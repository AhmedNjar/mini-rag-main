from enum import Enum

class ResponseEnums(Enum):
    NO_FILE_PROVIDED = "no_file_provided"
    INVALID_FILE_TYPE = "invalid_file_type"
    FILE_SIZE_EXCEEDS_LIMIT = "file_size_exceeds_limit"
    FILE_IS_VALID_AND_MEETS_THE_REQUIREMENTS = "file_is_valid_and_meets_the_requirements"
    FILE_UPLOAD_FAILED = "file_upload_failed"
    PROCESSING_FAILED = "processing_failed"
    PROCESSING_SUCCESSFUL = "processing_successful"