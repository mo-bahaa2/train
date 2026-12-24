# Portfolio Vault Backend (FastAPI + Supabase + Swagger)

## 1. Create the Table in Supabase
Open your Supabase project -> **SQL Editor**, paste and run `supabase_schema.sql`.

## 2. Configure `.env`
Copy `.env.example` to `.env` and add your Supabase credentials:
```env
SUPABASE_URL=https://your-project-ref.supabase.co
SUPABASE_KEY=your-supabase-service-role-or-anon-key
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

## 3. Run the Server
```bash
.\venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```
- Swagger UI: http://127.0.0.1:8000/docs
- Endpoints:
  - `POST /api/suggestions` — save contributor name, tool URL, category, note, and timestamp
  - `GET /api/suggestions` — view all suggestions ordered by `id`
  - `DELETE /api/suggestions/{suggestion_id}` — delete any suggestion by `id`
