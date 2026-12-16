from fastapi import FastAPI, Path
from fastapi.responses import JSONResponse
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

'''
In-memory storage for tasks. In a real application, this would be replaced with a database or other persistent storage.
'''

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

class createTask(BaseModel):
    title: Optional[str] = None

'''
Stage 1: Implement the GET endpoints for retrieving tasks and health check.
'''

@app.get("/")
async def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
async def health_check():
    return { "status": "ok" }

'''
Stage 2: Implement the GET endpoint for retrieving the list of tasks and a specific task by ID.
'''

@app.get("/tasks")
async def get_task():
    return tasks

@app.get("/tasks/{id}")
async def get_task(id: int = Path(..., description="The ID of the task to retrieve")):
    task = next((task for task in tasks if task.get("id") == id), None)

    if task is None:
        return JSONResponse(
            status_code=404, 
            content={"error": f"Task {id} not found"}
            )

    return task

'''
Stage 3: Implement the POST endpoint for creating a new task.
'''

@app.post("/tasks", status_code=201)
async def create_task(*, newTask: createTask):
    title = newTask.title.strip() if newTask.title else None

    if not newTask.title:
        return JSONResponse(
            status_code=400, 
            content={"error": "Title is required and cannot be empty"}
            )

    id = len(tasks) + 1
    done = False

    new_task = {
        "id": id,
        "title": title,
        "done": done
    }
    tasks.append(new_task)

    return new_task

