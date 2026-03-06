# 🎓 Student-Teacher Management API

A REST API built with **FastAPI** for managing student records in a college environment. Teachers have full control over student data, while students can only view their own profiles.

---

## 🛠️ Tech Stack

- **FastAPI** — Web framework
- **Pydantic** — Data validation and schemas
- **Uvicorn** — ASGI server
- **JSON** — Data storage

---

## 📁 Project Structure

```
Student Management API/
│
├── Data/
│   ├── data_operations.py   # load_data() and save_data() functions
│   └── students.json        # JSON file acting as database
│
├── Routers/
│   ├── students.py          # Student routes (view own profile)
│   └── teachers.py          # Teacher routes (full CRUD)
│
├── Schemas/
│   ├── students.py          # Student Pydantic model
│   └── studentUpdate.py     # Partial update schema
│
├── main.py                  # FastAPI app entry point
├── requirements.txt
└── .gitignore
```

---

## 🔗 API Endpoints

### 🟢 Health Check
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Check if API is running |

### 👨‍🎓 Student Routes (`/student`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/student/profile/{roll_no}` | View own profile by Roll No. |

### 👨‍🏫 Teacher Routes (`/teacher`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/teacher/view_all_students` | View all students |
| GET | `/teacher/search_student/{roll_no}` | Search student by Roll No. |
| POST | `/teacher/create_new_student` | Add a new student |
| PUT | `/teacher/update_student_profile/{roll_no}` | Update student details |
| DELETE | `/teacher/delete_student/{roll_no}` | Delete a student |

---

## 📋 Student Schema

| Field | Type | Validation |
|-------|------|------------|
| `roll_no` | str | Auto-uppercased (e.g. AL001) |
| `name` | str | Auto title-cased |
| `gender` | Literal | Male / Female / Other |
| `branch` | Literal | CSE / AIML / ME / EC / CE |
| `cgpa` | float | 0 < cgpa < 10 |
| `age` | int | 0 < age < 120 |
| `phone` | str | 10 digit number |
| `email` | EmailStr | Valid email, must be unique |
| `city` | str | Auto-capitalized |

---

## ⚙️ How to Run

**1. Clone the repository**
```bash
git clone https://github.com/your-username/student-management-api.git
cd student-management-api
```

**2. Create and activate virtual environment**
```bash
python -m venv myenv

# Windows
myenv\Scripts\activate

# Mac/Linux
source myenv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the server**
```bash
uvicorn main:app --reload
```

**5. Open API docs**
```
http://127.0.0.1:8000/docs
```

---

## 👨‍💻 Developer

**Pranjal** — B.Tech CSE (AIML), 6th Semester  
Sushila Devi Bansal College of Engineering, Indore  
