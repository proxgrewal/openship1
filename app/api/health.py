from fastapi import APIRouter
from starlette import status

router = APIRouter()

# Health
@router.get("/health",tags=["Health"],
    summary="Perform a Health Check",
    response_description="Return HTTP Status Code 200 (OK)",
    status_code=status.HTTP_200_OK
)
def get_health():
    return {"status":"ok"}