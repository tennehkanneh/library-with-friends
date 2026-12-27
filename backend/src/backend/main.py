from fastapi import FastAPI

app = FastAPI(title="Library with Friends")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}