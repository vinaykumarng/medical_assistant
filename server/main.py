from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from middlewares.exception_handlers import catch_exception_middleware

app = FastAPI(title="Medical Assistant",description="API for Medical Assistant")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

#middle ware exeption
app.middleware("http")(catch_exception_middleware)
#routes

#1. upload pdfs.
#2. ask quire
