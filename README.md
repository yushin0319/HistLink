# HistLink

歴史用語連鎖クイズ。Term と Edge のグラフをたどってゴールを目指すゲーム。GitHub description: 「歴史しりとり的なやつ」。

- **本番（Frontend）**: https://histlink.onrender.com
- **API（Backend）**: https://histlink-backend.onrender.com

## スタック

- Backend: Python / FastAPI / SQLAlchemy（エンジン・セッションと `text()` の生 SQL。ORM モデルは無い）/ Pydantic + pydantic-settings / pytest + Hypothesis / ruff（uv 管理）
- Frontend: TypeScript / React / Vite / MUI / Zustand / axios / vitest / Playwright（E2E）/ Biome
- Studio（管理画面。ローカル専用で本番デプロイは無い）: TypeScript / React / Vite / MUI + MUI X Data Grid / react-router / React Hook Form / TanStack Query / vitest（Refine は採用していない）
- パッケージマネージャ: Bun（ルート / frontend / studio にそれぞれ `bun.lock`。ルートは Biome・Husky・lint-staged のみ）
- DB: PostgreSQL（Docker local / Supabase 本番）
- デプロイ: Render（FE: Static / BE: Web Service）

## 開発

```bash
# Backend (uv)
cd backend
uv sync --extra dev          # dev は [project.optional-dependencies]（dependency-groups は無い）
uv run pytest --cov=app
uv run uvicorn app.main:app --reload

# Frontend (Bun)
cd frontend
bun install
bun run dev          # :5173
bunx vitest run      # CI と同じ。package.json の test は watch モード
bun run build

# Studio（管理画面、Bun）
cd studio
bun install
bun run dev          # :5174。vite proxy で /api/admin/* → http://localhost:8000/admin/*
bun run test:run
bun run build

# Lint（リポルート）
bunx @biomejs/biome check .

# Docker（ルートの .env が必要。.env.example をコピー）
docker compose up -d postgres   # DB だけ（schema.sql / seed.sql を初回に投入）
docker compose up -d            # postgres + backend(:8000) + frontend(:80) をまとめて起動
docker compose down -v          # リセット
```

環境変数: backend は `DATABASE_URL`（必須）と `ADMIN_SECRET`（管理 API）、`CORS_ORIGINS`（任意）。frontend は `VITE_API_BASE_URL`（未設定なら `http://localhost:8000`）、studio は `VITE_ADMIN_SECRET`（Bearer トークンとして送る）。

E2E（Playwright）は CI では走らない。frontend（:5173）と backend を起動してから `cd frontend && bunx playwright test`。

## デプロイ

- Render（main push で自動。Render のサービス設定はリポ外）。本番 DB は Supabase（Session Mode、`backend/.env.example`）
- n8n `cron/health-check` が `/health` を定期的に叩いてスピンダウンを防ぐ
- CI は `.github/workflows/`（`ci.yml` / `test.yml`）、PR レビューは `gemini-review.yml`

## 運用ルール

- main 直 commit 禁止、PR 経由でマージ
- 管理 API（`/admin/*`）は `verify_admin_token`（Bearer トークン）で認証必須

詳細は [CLAUDE.md](CLAUDE.md) を参照。
