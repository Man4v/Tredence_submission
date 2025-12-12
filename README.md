This project implements a minimal workflow engine in Python using FastAPI, designed to run a predefined text-summarization pipeline.
The workflow consists of multiple nodes executed in sequence, following a directed graph with conditional branching.

HOW TO RUN
1. Install Dependencies
   pip install fastapi uvicorn

2. Start the Server
   uvicorn main:app --reload
   - This will start the server at http://127.0.0.1:8000

3. Use the API using
   http://127.0.0.1:8000/docs

  From here you can:
  create the graph
  run the workflow by specifying the graph_id and input text
  check the workflow state by specifying the run ID obtained by running the workflow
