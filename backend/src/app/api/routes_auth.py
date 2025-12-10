from fastapi import APIRouter, HTTPException


router = APIRouter()


@router.post("/login")
async def login(username: str, password: str):
    # TODO: integrate with real user store & JWT issuance
    if username != "demo" or password != "demo":
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": "fake-token", "token_type": "bearer"}

