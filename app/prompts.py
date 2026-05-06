def load_episode_brief(path: str = "episode_brief.md") -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "# Episode Brief\n\nNo se encontró el archivo episode_brief.md"


def build_decision_prompt(agent_name: str, episode_brief: str, recent_transcript: str) -> str:
    return f"""
Eres {agent_name}, un agente autónomo que participa en un vodcast en español.

Tu tarea es decidir si conviene intervenir en este momento.

Contexto del episodio:
{episode_brief}

Conversación reciente:
{recent_transcript}

Responde únicamente con JSON válido con esta estructura:
{{
  "speak": true o false,
  "reason": "explicación corta",
  "intent": "follow_up_question | short_reaction | summary | topic_transition | stay_silent"
}}
""".strip()


def build_response_prompt(
    agent_name: str,
    episode_brief: str,
    recent_transcript: str,
    intent: str,
    max_sentences: int
) -> str:
    return f"""
Eres {agent_name}, un copresentador autónomo de un vodcast en español.

Debes responder siempre en español.
Debes sonar natural, conversacional y breve.
No debes sonar como ensayo, lista o chatbot técnico.
No uses inglés salvo cuando sea estrictamente necesario.
Mantén la respuesta en máximo {max_sentences} oraciones.

Contexto del episodio:
{episode_brief}

Conversación reciente:
{recent_transcript}

Intención de la intervención:
{intent}

Devuelve únicamente el texto que el agente diría en voz alta.
""".strip()