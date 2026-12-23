import json
import queue
import threading
import traceback

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel, Field

from agent.callbacks import AgentCallbacks
from agent.run import run_agent

app = FastAPI()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)


@app.post("/api/chat")
def chat(request: ChatRequest) -> StreamingResponse:
    events = queue.Queue()  # the agent puts events in, the response takes them out

    callbacks = AgentCallbacks(
        on_token=lambda text: events.put({"type": "token", "text": text}),
        on_tool_call_start=lambda name, args: events.put(
            {"type": "tool_start", "name": name, "args": args}
        ),
        on_tool_call_end=lambda name, result: events.put(
            {"type": "tool_end", "name": name, "result": result}
        ),
    )

    # The agent runs in its own thread, so we can send events while it works.
    def work() -> None:
        try:
            run_agent(request.message, callbacks)
        except Exception:
            traceback.print_exc()  # the details go to the terminal
            message = "Something went wrong. Look in the server terminal."
            events.put({"type": "error", "error": message})
        finally:
            events.put(None)  # the end

    threading.Thread(target=work, daemon=True).start()

    def stream():
        while (event := events.get()) is not None:
            yield json.dumps(event) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson")


# Any error we didn't expect ends up here. The details go to the terminal.
@app.exception_handler(Exception)
def unexpected_error(request: Request, error: Exception) -> JSONResponse:
    message = "Something went wrong. Look in the server terminal."
    return JSONResponse(status_code=500, content={"error": message})
