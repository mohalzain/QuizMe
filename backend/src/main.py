from fastapi import FastAPI, Response, Request
from handler import request_handler
from verify_answers import verify_answers
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path
from os import path

import json
import asyncio
from fastapi.staticfiles import StaticFiles
from fastapi import Cookie


FRONTEND_DIR = path.join(Path(__file__).resolve().parent.parent.parent,"frontend")
print(FRONTEND_DIR)


app = FastAPI()



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)


@app.get("/")
@app.get("/")
async def home():
    print("HOME ROUTE HIT")
    return FileResponse(f'{FRONTEND_DIR}/home.html')

@app.post("/api")
async def res(response: Response,request: Request):
    return await request_handler(response, request)
    

@app.post('/check-answer-api')
async def verifyAnswers(response: Response,request: Request):
    return await verify_answers(response ,request)
   


app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
