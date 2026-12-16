from fastapi import FastAPI, Path
from fastapi.responses import JSONResponse

app = FastAPI()

tasks = [
    {
        "id": 1,
        "title": "First task",
        "done": False
    },
    {
        "id": 2,
        "title": "Second task",
        "done": False
    },
    {
        "id": 3,
        "title": "Third task",
        "done": False
    }
]

@app.get("/")
async def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
async def health_check():
    return { "status": "ok" }

@app.get("/tasks")
async def get_task():
    return tasks

@app.get("/tasks/{id}", status_code=200)
async def get_task(id: int = Path(..., description="The ID of the task to retrieve")):
    task = next((task for task in tasks if task.get("id") == id), None)

    if task is None:
        return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})

    return task