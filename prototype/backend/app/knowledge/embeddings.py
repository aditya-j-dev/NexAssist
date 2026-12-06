from functools import lru_cache

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def embedding_model(local_files_only: bool = True):
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(
        MODEL_NAME, device="cpu", local_files_only=local_files_only
    )


def embed(text: str, *, local_files_only: bool = True) -> str:
    values = embedding_model(local_files_only).encode(text).tolist()
    return "[" + ",".join(map(str, values)) + "]"
