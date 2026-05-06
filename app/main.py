import json
from pathlib import Path

from loguru import logger

from app.config import settings
from app.transcriber import SpanishTranscriber
from app.memory import ConversationMemory
from app.prompts import load_episode_brief, build_decision_prompt, build_response_prompt
from app.deepseek_client import DeepSeekClient
from app.tts import TTSOutput
from app.audio_io import print_input_devices, record_chunk_to_tempfile


def parse_decision(raw_text: str) -> dict:
    try:
        return json.loads(raw_text)
    except json.JSONDecodeError:
        return {
            "speak": False,
            "reason": "No se pudo parsear la respuesta como JSON",
            "intent": "stay_silent"
        }


def cleanup_temp_file(path_str: str):
    try:
        path = Path(path_str)
        if path.exists():
            path.unlink()
    except Exception as e:
        logger.warning(f"No se pudo borrar archivo temporal {path_str}: {e}")


def main():
    logger.info("Iniciando agente autónomo para vodcast en español")
    logger.info(f"Chunk seconds={settings.chunk_seconds} | RMS silence threshold={settings.silence_rms_threshold}")

    episode_brief = load_episode_brief()
    memory = ConversationMemory(max_turns=settings.max_transcript_turns)

    transcriber = SpanishTranscriber(
        model_name=settings.whisper_model,
        device=settings.whisper_device,
        compute_type=settings.whisper_compute_type
    )

    deepseek = DeepSeekClient(
        api_key=settings.deepseek_api_key,
        api_url=settings.deepseek_api_url,
        model=settings.deepseek_model
    )

    tts = TTSOutput()

    print_input_devices()
    print("Presiona Ctrl+C para detener el agente.\n")

    while True:
        temp_audio_path = None
        try:
            temp_audio_path, rms = record_chunk_to_tempfile()
            logger.info(f"RMS del chunk: {rms:.6f}")

            if rms < settings.silence_rms_threshold:
                logger.info("Chunk ignorado por silencio.")
                cleanup_temp_file(temp_audio_path)
                continue

            transcript = transcriber.transcribe_file(temp_audio_path)
            cleanup_temp_file(temp_audio_path)

            if not transcript:
                logger.info("Transcripción vacía. Se ignora el chunk.")
                continue

            print(f"\nHOST: {transcript}\n")
            memory.add_turn("Host", transcript)
            recent_transcript = memory.get_recent_transcript()

            decision_prompt = build_decision_prompt(
                agent_name=settings.agent_name,
                episode_brief=episode_brief,
                recent_transcript=recent_transcript
            )

            raw_decision = deepseek.generate(decision_prompt)
            logger.info(f"Decisión cruda: {raw_decision}")

            decision = parse_decision(raw_decision)

            if not decision.get("speak", False):
                logger.info(f"El agente no hablará. Razón: {decision.get('reason', 'sin razón')}")
                continue

            response_prompt = build_response_prompt(
                agent_name=settings.agent_name,
                episode_brief=episode_brief,
                recent_transcript=recent_transcript,
                intent=decision.get("intent", "short_reaction"),
                max_sentences=settings.max_response_sentences
            )

            agent_response = deepseek.generate(response_prompt).strip()

            if not agent_response:
                logger.warning("La respuesta del agente llegó vacía. No se reproducirá audio.")
                continue

            memory.add_turn(settings.agent_name, agent_response)

            logger.info(f"Respuesta del agente: {agent_response}")
            tts.speak(agent_response)

        except KeyboardInterrupt:
            print("\nAgente detenido por el usuario.")
            if temp_audio_path:
                cleanup_temp_file(temp_audio_path)
            break
        except Exception as e:
            logger.exception(f"Error en el loop principal: {e}")
            if temp_audio_path:
                cleanup_temp_file(temp_audio_path)


if __name__ == "__main__":
    main()