from fastapi import FastAPI

app = FastAPI(title="LinguaQuest Backend", description="AI Services for LinguaQuest Mobile App")

@app.get("/")
async def root():
    return {"message": "Welcome to LinguaQuest Backend"}

@app.get("/health")
async def health():
    return {"status": "healthy"}