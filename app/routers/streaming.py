from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse

from app.dependencies import premium_required


router = APIRouter()



@router.get("/video/{filename}")
def stream_video(
    filename:str,
    user=Depends(premium_required)
):

    path=f"app/uploads/videos/{filename}"

    return FileResponse(
        path,
        media_type="video/mp4"
    )



@router.get("/music/{filename}")
def stream_music(
    filename:str,
    user=Depends(premium_required)
):

    path=f"app/uploads/music/{filename}"

    return FileResponse(
        path,
        media_type="audio/mpeg"
    )