"""
Inicia a API web do Agente REACT.
Uso: python run_api.py
Railway e outras clouds definem PORT dinamicamente.
"""

import os
import uvicorn

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run(
        "api.app:app",
        host="0.0.0.0",
        port=port,
        reload=False,
    )
