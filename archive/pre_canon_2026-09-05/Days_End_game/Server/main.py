from fastapi import FastAPI
from server.api.routes import router  # Import the router from routes.py

app = FastAPI(title="Days End Server Prototype")

# Include API routes
app.include_router(router)

# Basic endpoint for testing
@app.get("/health")
def health_check():
    return {"status": "running", "version": "0.1 prototype"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)