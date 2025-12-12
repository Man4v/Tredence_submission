from graph import Graph
from workflows.nodes import (
    split_text,
    generate_summaries,
    merge_summaries,
    refine_summary,
    check_limit
)

def get_workflow_graph():
    nodes_map = {
        "split_text": split_text,
        "generate_summaries": generate_summaries,
        "merge_summaries": merge_summaries,
        "refine_summary": refine_summary,
        "check_limit": check_limit
    }

    edges = {
        "split_text": "generate_summaries",
        "generate_summaries": "merge_summaries",
        "merge_summaries": "refine_summary",
        "refine_summary": "check_limit",
        "check_limit": {
            "done": None,
            "not_done": "refine_summary"
        }
    }

    return Graph(
        nodes_map=nodes_map,
        edges=edges,
        start_node="split_text"
    )
