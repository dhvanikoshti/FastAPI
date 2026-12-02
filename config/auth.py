from fastapi import Header, HTTPException, status


def check_token(token: str | None = Header(default=None)):
    if token != "abc":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing token",
        )