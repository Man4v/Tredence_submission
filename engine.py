from uuid import uuid4

class WorkflowEngine:
    def run(self, graph, initial_state: dict):
        run_id = str(uuid4())
        state = initial_state.copy()
        logs = []

        current = graph.start_node

        while True:
            state, log_entry = self.execute_node(current, state, graph.nodes_map)
            logs.append(log_entry)

            if state.get("done", False):
                break

            next_node = graph.get_next_node(current, state)
            if next_node is None:
                break

            current = next_node

        return run_id, state, logs


    def execute_node(self, node_name: str, state: dict, nodes_map: dict):
        if node_name not in nodes_map:
            raise ValueError(f"Node '{node_name}' is not defined")

        node_fn = nodes_map[node_name]

        before = state.copy()
        updated_state = node_fn(state)

        log_entry = {
            "node": node_name,
            "before": before,
            "after": updated_state.copy()
        }

        return updated_state, log_entry
