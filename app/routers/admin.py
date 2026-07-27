from fastapi import APIRouter, Depends, UploadFile, File
from app.dependencies import admin_required
from app.utils.file_handler import save_file

router = APIRouter()


@router.post("/upload/video")
def upload_video(
    file: UploadFile = File(...),
    admin=Depends(admin_required)
):

    path = save_file(
        file,
        "app/uploads/videos"
    )

    return {
        "message": "Video uploaded successfully",
        "file_path": path
    }



@router.post("/upload/music")
def upload_music(
    file: UploadFile = File(...),
    admin=Depends(admin_required)
):

    path = save_file(
        file,
        "app/uploads/music"
    )

    return {
        "message": "Music uploaded successfully",
        "file_path": path
    }