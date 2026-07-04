# Workflow-CI — Heart Failure (Kriteria 3, Advance)

CI otomatis: `mlflow run` → build Docker image dari model → **push ke Docker Hub**.

## Struktur
```
Workflow-CI/
├── .github/workflows/ci.yml     # pipeline CI/CD
└── MLProject/
    ├── MLProject                # definisi MLflow Project
    ├── conda.yaml               # environment
    ├── modelling.py             # training (log model artefak "model")
    └── heart_preprocessing.csv  # dataset siap latih
```

## Yang HARUS Anda set (GitHub Secrets)
Repo GitHub → **Settings → Secrets and variables → Actions → New repository secret**:
| Nama secret | Isi |
|-------------|-----|
| `DOCKER_HUB_USERNAME` | username Docker Hub Anda |
| `DOCKER_HUB_TOKEN` | Access Token Docker Hub (Docker Hub → Account Settings → Security → New Access Token, permission **Read & Write**) |

> Tanpa 2 secret ini, step build/push Docker akan gagal.

## Alur CI (otomatis saat push ke main)
1. Setup Python 3.12.7 + install mlflow/sklearn/pandas.
2. `mlflow run MLProject --env-manager=local` → latih model, simpan run.
3. Ambil `run_id` terbaru dari `mlruns/0/`.
4. `mlflow models build-docker --model-uri runs:/$RUN_ID/model --name heart-failure-cc`.
5. Login Docker Hub → tag → **push** `handokobeni/heart-failure-cc:latest`.

## Cara uji lokal (opsional, butuh Docker)
```bash
cd Workflow-CI
mlflow run MLProject --env-manager=local
RUN_ID=$(ls -td mlruns/0/*/ | head -n 1 | cut -d'/' -f3)
mlflow models build-docker --model-uri "runs:/$RUN_ID/model" --name heart-failure-cc
docker run -p 5005:8080 heart-failure-cc   # uji endpoint /invocations
```

## Setelah CI hijau
- Cek image muncul di Docker Hub: `https://hub.docker.com/r/handokobeni/heart-failure-cc`.
- Simpan tautan Docker Hub itu (dibutuhkan sebagai bukti Advance + dipakai di Kriteria 4).
