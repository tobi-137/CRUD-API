from fastapi import FastAPI, Path
from fastapi.responses import JSONResponse
from typing import Optional
from pydantic import BaseModel

app = FastAPI(
    title="Simple CRUD API",
    description="A simple CRUD API for managing tasks."
)

'''
In-memory storage for tasks. In a real application, this would be replaced with a database or other persistent storage.
'''

tasks = [
    {
        "id": 1,
        "title": "Eat breakfast",
        "done": False
    },
    {
        "id": 2,
        "title": "Feed dawgs",
        "done": False
    },
    {
        "id": 3,
        "title": "Game all day",
        "done": False
    }
]

class CreateTask(BaseModel):
    title: Optional[str] = None

class UpdateTask(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None

'''
Stage 1: Implement the GET endpoints for root and health check.
'''

@app.get(
    "/",
    summary="Root endpoint",
    description="Returns the name of the API along with available endpoints."
)
async def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/health", "/tasks", "/stats", "/reset"] }

@app.get(
    "/health",
    summary="Health check endpoint",
    description="Returns the health status of the API."
)
async def health_check():
    return { "status": "ok" }

'''
Stage 2: Implement the GET endpoint for retrieving the list of tasks and a specific task by ID.
'''

'''
EXTRA: Filtering with query parameters for retrieving tasks based on their completion status.
'''

'''
EXTRA: Searching for tasks based on their title using query parameters.
'''

@app.get(
    "/tasks",
    summary="Retrieve the list of tasks",
    description="Retrieve the list of tasks. Returns an empty list if no tasks are found."
)
async def get_task(done: Optional[bool] = None, search: Optional[str] = None):
    if done is None and search is None:
        return tasks

    filtered_tasks = tasks
    if done is not None:
        filtered_tasks = [task for task in filtered_tasks if task.get("done") == done]

    if search is not None:
        filtered_tasks = [task for task in filtered_tasks if search.lower() in task.get("title", "").lower()]

    return filtered_tasks

@app.get(
    "/tasks/{id}",
    summary="Retrieve a specific task",
    description="Retrieve a specific task by its ID."
)
async def get_task(id: int):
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

@app.post(
    "/tasks",
    status_code=201,
    summary="Create a new task",
    description="Create a new task with the provided details."
)
async def create_task(*, newTask: CreateTask):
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

'''
Stage 4: Implement the PUT endpoint for updating an existing id's details or status and the DELETE endpoint for deleting a task by ID.
'''

@app.put(
    "/tasks/{id}",
    status_code=200,
    summary="Update an existing task",
    description="Update an existing task with the provided details."
)
async def update_task(id: int, updatedTask: UpdateTask):
    task = next((task for task in tasks if task.get("id") == id), None)

    if task is None:
        return JSONResponse(
            status_code=404, 
            content={"error": f"Task {id} not found"}
        )
    
    updatedTask.title = updatedTask.title.strip() if updatedTask.title else None

    if updatedTask.title is None and updatedTask.done is None:
        print(updatedTask.title, updatedTask.done)
        return JSONResponse(
            status_code=400, 
            content={"error": "Request body must include title and/or done"}
        )

    if updatedTask.title is not None:
        task["title"] = updatedTask.title.strip()
        
    if updatedTask.done is not None:
        task["done"] = updatedTask.done 

    return task

@app.delete(
    "/tasks/{id}",
    status_code=204,
    summary="Delete a task",
    description="Delete a task by its ID."
)
async def delete_task(id: int):
    task = next((task for task in tasks if task.get("id") == id), None)

    if task is None:
        return JSONResponse(
            status_code=404, 
            content={"error": f"Task {id} not found"}
        )

    tasks.remove(task)

'''
EXTRA: Implement an endpoint to retrieve statistics about tasks, including counts of completed and pending tasks.
'''

@app.get(
        "/stats",
        summary="Retrieve task statistics based on completion status",
        description="Retrieve statistics about tasks, including counts of completed and pending tasks."
)
async def get_task_stats():
    total_tasks = len(tasks)
    completed_tasks = len([task for task in tasks if task.get("done")])
    pending_tasks = len([task for task in tasks if not task.get("done")])

    return {
        "total": total_tasks,
        "done": completed_tasks,
        "open": pending_tasks
    }

'''
EXTRA: Implement an endpoint to reset the task list.
'''

@app.post(
        "/reset",
        summary="Reset the task list to its initial state",
        description="Reset the task list to its initial state with predefined tasks."
)
async def reset_tasks():
    global tasks
    tasks = [
        {
            "id": 1,
            "title": "Eat breakfast",
            "done": False
        },
        {
            "id": 2,
            "title": "Feed dawgs",
            "done": False
        },
        {
            "id": 3,
            "title": "Game all day",
            "done": False
        }
    ]
    return tasks