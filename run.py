import sys
import os
import uvicorn

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from src.api.routes import app  

if __name__ == "__main__":
    uvicorn.run("api.routes:app", host="127.0.0.1", port=8000, reload=True)
