import uuid
import sqlite3
from typing import List, Tuple

import uvicorn
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer

from pydantic import BaseModel

DB_PATH = "/app_container/app/data/dummy.db"

# CORS stuff
origins = [
    "http://localhost:3000/",
    "http://localhost:3000",
    "http://localhost:18080/",
    "http://localhost:18080",
]

app = FastAPI(root_path="/backend", debug=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["OPTIONS", "GET", "POST"],
    allow_headers=[
        "Authorization",
        "Content-Type",
        "Accept",
        "Access-Control-Allow-Origin",
        "Access-Control-Allow-Headers",
        "Access-Control-Request-Method",
        "Origin",
        "Vary",
    ],
)

# OAuth2PasswordBearer is used to get the token from the request header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class DummyData(BaseModel):
    dummy_id: int
    dummy_data: str


# Function to create a database connection
def get_db():
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
    finally:
        conn.close()


@app.get("/validate-token")
def validate_token(
    token: str = Depends(oauth2_scheme), db: sqlite3.Connection = Depends(get_db)
):
    """Validate the token from the request header by checking if the token exists in the database."""
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization scheme.",
        )
    # Check if the token exists in the database
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE token = ?", (token,))
    token_exists = cursor.fetchone()

    if not token_exists:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token.",
        )

    return {"status": status.HTTP_200_OK, "valid": "true"}


# @app.get("/api/coffeepot")
# def coffeepot():
#     """Endpoint for testing connection"""
#     conn = sqlite3.connect(DB_PATH)
#     cur = conn.cursor()
#     # get all tables in db
#     cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
#     tables = cur.fetchall()
#     conn.close()
#     print(tables)
#     # check if the database file exists
#     return {"status": status.HTTP_418_IM_A_TEAPOT, "message": "I'm a teapot"}


@app.get("/dummy")
def get_dummy():
    """Get all dummy data from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM dummy")
    dummies = cursor.fetchall()
    conn.close()
    # convert to array
    dummy_array = [
        {"dummy_id": int(dummy[0]), "dumy_data": dummy[1]} for dummy in dummies
    ]
    return dummy_array


if __name__ == "__main__":
    # app runs with uvicorn continuously
    uvicorn.run(
        "main:app",
        port=18080,
        host="0.0.0.0",
        log_level="debug",
        proxy_headers=True,
    )
