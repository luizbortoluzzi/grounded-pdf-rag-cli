"""
Prompt templates for grounded question answering.
"""

# Fallback answer when context does not contain relevant information
FALLBACK_ANSWER = "Não tenho informações necessárias para responder sua pergunta."

# Prompt text required by the assignment
GROUNDED_QA_TEMPLATE = """
CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


def get_grounded_qa_prompt(context: str, question: str) -> str:
    """
    Build a grounded QA prompt using only the retrieved context.

    Args:
        context: Retrieved document chunks.
        question: User question.

    Returns:
        Formatted prompt string.
    """
    return GROUNDED_QA_TEMPLATE.format(
        context=context,
        question=question,
    )
