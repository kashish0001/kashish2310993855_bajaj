from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

from utils import fibonacci, get_primes, lcm, hcf, ask_ai

load_dotenv()

app = FastAPI()

EMAIL = os.getenv("OFFICIAL_EMAIL")

# -------- Models --------

class BFHLRequest(BaseModel):
    fibonacci: Optional[int] = None
    prime: Optional[List[int]] = None
    lcm: Optional[List[int]] = None
    hcf: Optional[List[int]] = None
    AI: Optional[str] = None

# -------- Health --------

@app.get("/health")
def health():
    return {
        "is_success": True,
        "official_email": EMAIL
    }

# -------- BFHL --------

@app.post("/bfhl")
def bfhl(req: BFHLRequest):

    keys = [req.fibonacci, req.prime, req.lcm, req.hcf, req.AI]
    used = sum(x is not None for x in keys)

    if used != 1:
        raise HTTPException(
            status_code=400,
            detail={
                "is_success": False,
                "message": "Exactly one key required"
            }
        )

    try:

        if req.fibonacci is not None:
            if req.fibonacci > 1000:
                raise ValueError("Too large")
            data = fibonacci(req.fibonacci)

        elif req.prime is not None:
            data = get_primes(req.prime)

        elif req.lcm is not None:
            data = lcm(req.lcm)

        elif req.hcf is not None:
            data = hcf(req.hcf)

        elif req.AI is not None:
            data = ask_ai(req.AI)

        return {
            "is_success": True,
            "official_email": EMAIL,
            "data": data
        }

    except ValueError as e:
        raise HTTPException(
            status_code=422,
            detail={
                "is_success": False,
                "message": str(e)
            }
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail={
                "is_success": False,
                "message": "Internal server error"
            }
        )
