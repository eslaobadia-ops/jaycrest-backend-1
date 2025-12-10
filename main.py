
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import auth, payments, users

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Jaycrest backend running"}

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(payments.router)
