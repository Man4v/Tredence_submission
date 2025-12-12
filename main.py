from fastapi import FastAPI, HTTPException
from uuid import uuid4

from engine import WorkflowEngine
from workflows.workflow import get_workflow_graph
from memory_store import graph_store, run_store
from models.graph_models import GraphRunRequest


app = FastAPI()


@app.post("/graph/create")
def create_graph():
    graph_id = str(uuid4())
    graph_store[graph_id] = get_workflow_graph()
    return {"graph_id": graph_id}


@app.post("/graph/run")
def run_graph(request: GraphRunRequest):

    if request.graph_id not in graph_store:
        raise HTTPException(status_code=404, detail="Graph not found")

    graph = graph_store[request.graph_id]

    engine = WorkflowEngine()
    run_id, final_state, logs = engine.run(graph, request.initial_state)

    run_store[run_id] = {
        "graph_id": request.graph_id,
        "state": final_state,
        "logs": logs,
        "status": "done"
    }

    return {
        "run_id": run_id,
        "final_state": final_state,
        "logs": logs
    }


@app.get("/graph/state/{run_id}")
def get_run_state(run_id: str):

    if run_id not in run_store:
        raise HTTPException(status_code=404, detail="Run not found")

    run = run_store[run_id]

    return {
        "state": run["state"],
        "logs": run["logs"],
        "status": run["status"]
    }
