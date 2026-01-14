# Me API Playground – Data Schema

## Overview
This project uses MongoDB to store profile-related data.
The API is designed to work with a **single profile document** that contains
personal information, skills, and projects.

---

## Database Details
- **Database Name:** me_api_db
- **Collection Name:** profiles
- **Database Type:** MongoDB

---

## Profile Document Schema

```json
{
  "name": "string",
  "role": "string",
  "skills": [
    "string"
  ],
  "projects": [
    {
      "title": "string",
      "description": "string",
      "tech": [
        "string"
      ]
    }
  ]
}
