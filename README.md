# Optimal-hospital-route
병원,약국 최적의 동선을 설계하기 위한 플젝

# HIRA Route Planner — Codespaces

## Quick Start (Codespaces)
1) 이 리포지토리를 GitHub에 생성하고 **Code → Create codespace on main**
2) `.env` 파일을 루트에 만들고, `.env.example` 참고해 키를 채웁니다.
   - 최소: `GOOGLE_MAPS_API_KEY`, `NEXT_PUBLIC_KAKAO_APP_KEY`
   - (선택) `HIRA_API_KEY`, `KAKAO_REST_KEY`
3) 터미널에서 백엔드 실행:
   ```bash
   source .venv/bin/activate
   uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload