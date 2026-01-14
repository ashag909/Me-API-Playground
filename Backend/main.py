from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db import profiles

app = FastAPI(title="Me API Playground")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/profile")
async def get_profile():
    return await profiles.find_one({}, {"_id": 0})


@app.get("/projects")
async def get_projects(skill: str | None = None):
    profile = await profiles.find_one({})
    if not profile:
        return [] # Return empty if no profile exists
    
    projects = profile.get("projects", [])

    if skill:
        skill_lower = skill.lower()
        # Filter projects that contain the skill in their "tech" list
        return [p for p in projects if skill_lower in [t.lower() for t in p.get("tech", [])]]

    return projects

@app.get("/skills/top")
async def top_skills():
    profile = await profiles.find_one({})
    return profile["skills"]


@app.get("/search")
async def search(q: str):
    profile = await profiles.find_one({})
    q = q.lower()

    return {
        "skills": [s for s in profile["skills"] if q in s.lower()],
        "projects": [p for p in profile["projects"] if q in p["title"].lower()]
    }
