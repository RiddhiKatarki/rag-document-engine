from supabase import create_client
from app.config import settings

supabase = create_client(
    settings.SUPABASE_URL,
    settings.SUPABASE_KEY
)


def upload_document(file_bytes, filename):

    supabase.storage.from_(settings.SUPABASE_BUCKET).upload(
        filename,
        file_bytes
    )

    return filename


def download_document(filename):

    response = supabase.storage.from_(settings.SUPABASE_BUCKET).download(
        filename
    )

    return response