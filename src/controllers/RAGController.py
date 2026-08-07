import logging


class RAGController:

    def __init__(
        self,
        project_id: str,
        vector_db,
        embedding_client,
        llm_client
    ):

        self.project_id = project_id
        self.vector_db = vector_db
        self.embedding_client = embedding_client
        self.llm_client = llm_client

        self.logger = logging.getLogger(__name__)

    def search_context(
        self,
        question: str,
        limit: int = 5
    ):

        question_embedding = self.embedding_client.embed_text(question)

        if question_embedding is None:
            return []

        results = self.vector_db.search_by_vector(
            collection_name=self.project_id,
            vector=question_embedding,
            limit=limit
        )

        self.logger.info(f"Retrieved {len(results)} search results")

        contexts = []
        seen = set()

        for result in results:

            text = result.get("text", "").strip()

            if text and text not in seen:
                contexts.append(text)
                seen.add(text)

        self.logger.info(f"Unique contexts: {len(contexts)}")

        return contexts

    def generate_answer(
        self,
        question: str,
        contexts: list
    ):

        if len(contexts) == 0:
            return "I couldn't find this information in the uploaded document."

        context_text = "\n\n".join(contexts)

        prompt = f"""
You are a professional AI assistant specialized in question answering.

Rules:
- Answer ONLY using the Context below.
- Never copy the Context word-for-word.
- Summarize the relevant information naturally.
- Keep the answer between 2 and 4 sentences.
- If the answer is not found in the Context, reply exactly:
"I couldn't find this information in the uploaded document."
- Answer in the same language as the user's question.

Context:
{context_text}

Question:
{question}

Answer:
"""

        answer = self.llm_client.generate_text(prompt=prompt)

        return answer.strip()