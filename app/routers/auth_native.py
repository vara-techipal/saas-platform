from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import httpx
from app.core.config import BASE_SIGNUP, CLIENT_ID

router = APIRouter(prefix="/auth/native", tags=["native-auth"])

class SignupIn(BaseModel):
    email: str
    password: str
    display_name: str

class SigninIn(BaseModel):
    email: str
    password: str

@router.post("/signup")
async def signup(data: SignupIn):
    async with httpx.AsyncClient() as client:
        # 1) Start the signup flow
        r1 = await client.post(
            f"{BASE_SIGNUP}/signup/v1.0/start",
            data={
              "client_id": CLIENT_ID,
              "login_hint": data.email,
              "password": data.password,
              "attributes": f'{{"displayName":"{data.display_name}"}}'
            }
        )
        r1.raise_for_status()
        cont_token = r1.json()["continuationToken"]

        # 2) Challenge step (e.g. email OTP)
        r2 = await client.post(
            f"{BASE_SIGNUP}/signup/v1.0/challenge",
            data={ "continuationToken": cont_token }
        )
        r2.raise_for_status()
        cont_token = r2.json()["continuationToken"]

        # 3) Continue (may return final continuationToken)
        r3 = await client.post(
            f"{BASE_SIGNUP}/signup/v1.0/continue",
            data={ "continuationToken": cont_token }
        )
        r3.raise_for_status()
        cont_token = r3.json()["continuationToken"]

        # 4) Exchange for tokens
        r4 = await client.post(
            f"{BASE_SIGNUP}/oauth2/v2.0/token",
            data={
              "grant_type": "continuation_token",
              "client_id": CLIENT_ID,
              "continuationToken": cont_token
            }
        )
        r4.raise_for_status()
        return r4.json()   # contains id_token, access_token, refresh_token


@router.post("/signin")
async def signin(data: SigninIn):
    async with httpx.AsyncClient() as client:
        # 1) Initiate password flow on the same policy
        r1 = await client.post(
            f"{BASE_SIGNUP}/oauth2/v2.0/initiate",
            data={"client_id": CLIENT_ID, "login_hint": data.email}
        )
        r1.raise_for_status()
        cont_token = r1.json()["continuationToken"]

        # 2) Challenge with password
        r2 = await client.post(
            f"{BASE_SIGNUP}/oauth2/v2.0/challenge",
            data={
              "continuationToken": cont_token,
              "challenge_type": "password",
              "response": data.password
            }
        )
        r2.raise_for_status()
        cont_token = r2.json()["continuationToken"]

        # 3) Exchange for tokens
        r3 = await client.post(
            f"{BASE_SIGNUP}/oauth2/v2.0/token",
            data={
              "grant_type": "continuation_token",
              "client_id": CLIENT_ID,
              "continuationToken": cont_token
            }
        )
        r3.raise_for_status()
        return r3.json()
