import asyncio
from db import profiles

async def seed():
    await profiles.delete_many({})

    await profiles.insert_one({
        "name": "Asha Rani Gouda",
        "role": "Python / Backend Developer",
        "skills": [
            "Python",
            "FastAPI",
            "MongoDB",
            "MySQL",
            "HTML",
            "CSS",
            "JavaScript"
        ],
        "projects": [
            {
                "title": "Hospital Appointment Management System",
                "description": "Backend system using FastAPI and MongoDB",
                "tech": ["FastAPI", "MongoDB"]
            },
            {
                "title": "Personal Expense Tracker",
                "description": "GUI-based tracker with database storage",
                "tech": ["Python", "MySQL"]
            }
        ]
    })

    print("Profile data seeded successfully")

asyncio.run(seed())
