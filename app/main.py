# app/main.py

"""
Purpose : Entry point for the Vela API; Render starts this app and Meta's webhook will hit it.

Contents :

* function(health) : liveness check for Render and uptime monitors

"""

from fastapi import FastAPI

app = FastAPI(title="Vela")


# health
@app.get("/health")
def health() -> dict[str, str]:
    """Report that the service is up.

    Returns:
        dict[str, str]: Always {"status": "ok"}.
    """

    return {"status": "ok"}
