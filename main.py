import asyncio

from dotenv import load_dotenv
from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli, llm
from livekit.agents.voice import VoicePipelineAgent as VoiceAssistant
from livekit.plugins import groq, silero
from api import AssistantFNC

load_dotenv()

async def entrypoint(ctx: JobContext):
    initial_ctx = llm.Context() .append(
        role="system",
        text=(
            "you are an AI voice assistant created by Livekit. Your interface with users will be voice. "
            "You should use short and concise responses, and avoiding usage of unpronounceable punctuation. "        
        ),
    )
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
    fnc_ctx = AssistantFNC() 

    assitant = VoiceAssistant(
        vad=silero.Vad.load(),
        stt=groq.STT(),
        llm=groq.LLM(),
        tts=groq.TTS(),
        chat_ctx=initial_ctx,
        fnc_ctx=fnc_ctx,
    )
    assitant.start(ctx.room)

    await asyncio.sleep(1)
    await assitant.say("hey, how can i help you today !", allow_interruptions=True)


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))