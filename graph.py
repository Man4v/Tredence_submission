#graph.py
class Graph:
    def __init__(self, nodes_map: dict, edges: dict, start_node: str):
        self.nodes_map = nodes_map
        self.edges = edges
        self.start_node = start_node

    def get_next_node(self, current_node: str, state: dict):

        next_data = self.edges.get(current_node)

        if isinstance(next_data, str):
            return next_data

        if isinstance(next_data, dict):
            if state.get("done", False):
                return next_data.get("done")
            else:
                return next_data.get("not_done")


        return None
