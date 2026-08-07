from fastapi import APIRouter, Request

from .schemes.query import QueryRequest
from src.controllers.RAGController import RAGController


query_router = APIRouter(
    prefix="/api/v1/query",
    tags=["query"]
)


@query_router.post("/{project_id}")
async def query_endpoint(
    request: Request,
    project_id: str,
    query_request: QueryRequest
):


    rag_controller = RAGController(
        project_id=project_id,
        vector_db=request.app.vector_db,
        embedding_client=request.app.embedding_client,
        llm_client=request.app.generation_client,
    )


    contexts = rag_controller.search_context(
        question=query_request.question
    )


    answer = rag_controller.generate_answer(
        question=query_request.question,
        contexts=contexts
    )


    return {
        "question": query_request.question,
        "answer": answer,
        "contexts": contexts
    }