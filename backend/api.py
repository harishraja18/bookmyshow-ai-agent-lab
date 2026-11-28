"""
FastAPI application serving BookMyShow REST APIs, static frontend, and agent hooks.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import os

from backend import services, database

# Initialize database on startup
database.init_db()

app = FastAPI(
    title="BookMyShow AI Agent Playground API",
    description="Backend API for BookMyShow clone designed for practicing LangChain, LangGraph, LangSmith, and DeepAgents.",
    version="1.0.0"
)

app.add_middleware(
    CORSMSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Booking System APIs ---

@app.get("/api/cities")
def get_cities():
    return services.get_all_cities()

@app.get("/api/movies")
def get_movies(city: Optional[str] = None, genre: Optional[str] = None):
    return services.list_movies(city=city, genre=genre)

@app.get("/api/movies/{movie_id}")
def get_movie(movie_id: str):
    movie = services.get_movie_details(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

@app.get("/api/shows")
def get_shows(movie: Optional[str] = None, city: Optional[str] = None):
    return services.get_theaters_and_shows(movie_id_or_title=movie, city=city)

@app.get("/api/shows/{show_id}/seats")
def get_seats(show_id: str):
    res = services.get_show_seats(show_id)
    if "error" in res:
        raise HTTPException(status_code=404, detail=res["error"])
    return res

class DirectBookingPayload(BaseModel):
    show_id: str
    seat_ids: List[str]
    user_name: str
    user_email: str

@app.post("/api/book")
def make_booking(payload: DirectBookingPayload):
    res = services.book_tickets(
        show_id=payload.show_id,
        seat_ids=payload.seat_ids,
        user_name=payload.user_name,
        user_email=payload.user_email
    )
    if not res.get("success"):
        raise HTTPException(status_code=400, detail=res.get("error"))
    return res

@app.get("/api/bookings/{booking_id}")
def get_booking_endpoint(booking_id: str):
    b = services.get_booking(booking_id)
    if not b:
        raise HTTPException(status_code=404, detail="Booking not found")
    return b

@app.delete("/api/bookings/{booking_id}")
def cancel_booking_endpoint(booking_id: str):
    res = services.cancel_booking(booking_id)
    if not res.get("success"):
        raise HTTPException(status_code=400, detail=res.get("error"))
    return res

# --- Agent Chat Gateway ---
class AgentChatRequest(BaseModel):
    message: str
    agent_type: Optional[str] = "langchain"  # "langchain", "langgraph", "deepagents"

@app.post("/api/agent/chat")
async def agent_chat(req: AgentChatRequest):
    """
    Hook endpoint for the frontend AI Assistant drawer.
    You can import and run your custom agent here from the langchain/ or langgraph/ folders!
    """
    msg = req.message
    agent_type = req.agent_type.lower()

    # Dynamic plug-in for user's agents
    try:
        if agent_type == "langchain":
            try:
                from langchain.agent_starter import run_custom_langchain_agent
                reply = run_custom_langchain_agent(msg)
                return {"reply": reply, "source": "langchain_custom"}
            except (ImportError, NotImplementedError, Exception) as e:
                try:
                    from langchain.example_solution import run_example_langchain_agent
                    reply = run_example_langchain_agent(msg)
                    return {"reply": reply, "source": "langchain_example"}
                except Exception as inner_e:
                    return {
                        "reply": f"Your LangChain agent is ready for you to build! Open `langchain/agent_starter.py` to write your custom agent. (Status: {str(inner_e)})",
                        "source": "placeholder"
                    }

        elif agent_type == "langgraph":
            try:
                from langgraph.graph_starter import run_custom_langgraph_agent
                reply = run_custom_langgraph_agent(msg)
                return {"reply": reply, "source": "langgraph_custom"}
            except (ImportError, NotImplementedError, Exception) as e:
                try:
                    from langgraph.example_solution import run_example_langgraph_agent
                    reply = run_example_langgraph_agent(msg)
                    return {"reply": reply, "source": "langgraph_example"}
                except Exception as inner_e:
                    return {
                        "reply": f"Your LangGraph state agent is ready for you to build! Open `langgraph/graph_starter.py` to design your graph nodes and edges. (Status: {str(inner_e)})",
                        "source": "placeholder"
                    }

        elif agent_type == "deepagents":
            try:
                from deepagents.deepagent_starter import run_custom_deep_agent
                reply = run_custom_deep_agent(msg)
                return {"reply": reply, "source": "deepagents_custom"}
            except (ImportError, NotImplementedError, Exception) as e:
                try:
                    from deepagents.example_solution import run_example_deep_agent
                    reply = run_example_deep_agent(msg)
                    return {"reply": reply, "source": "deepagents_example"}
                except Exception as inner_e:
                    return {
                        "reply": f"Multi-Agent DeepAgent playground ready in `deepagents/deepagent_starter.py`! Build your supervisor & specialist team. (Status: {str(inner_e)})",
                        "source": "placeholder"
                    }

    except Exception as general_e:
        return {"reply": f"Agent error: {str(general_e)}", "source": "error"}

    return {"reply": f"Received: '{msg}'. Build your agent logic in the agent folders!", "source": "default"}

# Mount frontend static directory
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(frontend_dir):
    app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

    @app.get("/")
    def serve_frontend():
        return FileResponse(os.path.join(frontend_dir, "index.html"))
