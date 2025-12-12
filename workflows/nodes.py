def split_text(state: dict):
    """
    Splits input_text into fixed-size chunks.
    """
    text = state.get("input_text", "")
    chunk_size = 300

    chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
    state["chunks"] = chunks
    return state


def generate_summaries(state: dict):
    """
    Creates a short summary for each chunk.
    Minimal fake logic: we take first 50 characters of each chunk.
    """
    summaries = [chunk[:50] + "..." for chunk in state.get("chunks", [])]
    state["summaries"] = summaries
    return state


def merge_summaries(state: dict):
    """
    Merges individual summaries into a single combined summary.
    """
    merged = " ".join(state.get("summaries", []))
    state["merged_summary"] = merged
    return state


def refine_summary(state: dict):
    """
    Refines the merged summary into a shorter final summary.
    Minimal fake refinement: truncate to 'limit' characters.
    """
    merged = state.get("merged_summary", "")
    limit = state.get("limit", 200)

    refined = merged[:limit]
    state["final_summary"] = refined
    return state


def check_limit(state: dict):
    """
    Checks if the final summary is within length limit.
    If yes → workflow ends (done=True)
    If no  → workflow loops back to refinement
    """
    limit = state.get("limit", 200)
    final_text = state.get("final_summary", "")

    state["done"] = len(final_text) <= limit
    return state
