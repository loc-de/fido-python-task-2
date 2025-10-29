from fastapi import FastAPI
from routers import notes
from utils import db

db.init()
#
app = FastAPI(title='notes api', version='1.0')

app.include_router(notes.router)


@app.get('/')
async def root():
    return {'name': 'notes api'}
