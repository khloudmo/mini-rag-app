from enum import Enum

class ResponseSignal(Enum):
    
    FILE_VALIDATED = "File is valid"
    FILE_TYPE_NOT_SUPPORTED = " file type not supported"
    FILE_SIZE_EXCEEDS_LIMIT = "File size exceeds the maximum allowed size"
    FILE_UPLOAD_SUCCESS = "File uploaded successfully"
    FILE_UPLOADED_FAILED = "File upload failed"
  