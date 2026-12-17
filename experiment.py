#!/usr/bin/env python3
"""Runner eksperimen RAG Parameter Exploration.

Menjalankan aplikasi FastAPI yang sama berulang kali dengan satu parameter
berubah per eksperimen (temperature, TOP_K, CHUNK_SIZE, CHUNK_OVERLAP).
Perubahan chunking selalu diikuti penghapusan folder qdrant_data/ dan
ingestion ulang PDF yang sama. Hasil aktual disimpan ke
experiment_results.json.

Cara pakai:
    python experiment.py
"""

import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = BASE_DIR / "docs" / "panduan-umkm-go-digital.pdf"
RESULTS_PATH = BASE_DIR / "experiment_results.json"
PORT = 8003
BASE_URL = f"http://127.0.0.1:{PORT}"

QUESTION_1 = (
    "Apa saja langkah mendaftarkan usaha ke Google Business Profile "
    "dan berapa lama proses verifikasinya?"
)
QUESTION_2 = (
    "Berapa biaya MDR QRIS untuk usaha mikro dan apa saja manfaat "
    "QRIS bagi UMKM?"
)

BASELINE = {
    "TEMPERATURE": "0.2",
    "TOP_K": "4",
    "CHUNK_SIZE": "100",
    "CHUNK_OVERLAP": "20",
}


def http_json(method, path, payload=None, timeout=180):
    data = json.dumps(payload).encode() if payload is not None else None
    request = urllib.request.Request(
        BASE_URL + path,
        data=data,
        method=method,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode())


def ingest():
    boundary = "----rag-experiment-boundary"
    pdf_bytes = PDF_PATH.read_bytes()
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; '
        f'filename="{PDF_PATH.name}"\r\n'
        "Content-Type: application/pdf\r\n\r\n"
    ).encode() + pdf_bytes + f"\r\n--{boundary}--\r\n".encode()
    request = urllib.request.Request(
        BASE_URL + "/ingest",
        data=body,
        method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(request, timeout=300) as response:
        return json.loads(response.read().decode())


class Server:
    def __init__(self, params):
        self.params = params
        self.process = None

    def __enter__(self):
        env = dict(os.environ)
        env.update(self.params)
        env.setdefault("HF_HUB_OFFLINE", "1")
        # httpx tidak dapat mem-parse entri IPv6 pada NO_PROXY bawaan
        # sebagian lingkungan; batasi ke host lokal saja.
        env["NO_PROXY"] = "localhost,127.0.0.1"
        env["no_proxy"] = "localhost,127.0.0.1"
        self.process = subprocess.Popen(
            [
                sys.executable, "-m", "uvicorn", "main:app",
                "--host", "127.0.0.1", "--port", str(PORT),
            ],
            cwd=BASE_DIR,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        deadline = time.time() + 240
        while time.time() < deadline:
            if self.process.poll() is not None:
                raise RuntimeError(
                    f"server berhenti saat start dengan params {self.params}"
                )
            try:
                if http_json("GET", "/health", timeout=5).get("status") == "OK":
                    return self
            except Exception:
                time.sleep(2)
        raise RuntimeError("server tidak siap dalam 240 detik")

    def __exit__(self, *exc):
        if self.process:
            self.process.terminate()
            try:
                self.process.wait(timeout=30)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=30)
        time.sleep(2)


def reset_qdrant():
    shutil.rmtree(BASE_DIR / "qdrant_data", ignore_errors=True)


def run_ask(params, question=QUESTION_1):
    with Server(params):
        return http_json("POST", "/ask", {"question": question})


def run_ingest_and_ask(params, question=QUESTION_1):
    reset_qdrant()
    with Server(params):
        ingest_result = ingest()
        ask_result = http_json("POST", "/ask", {"question": question})
    return ingest_result, ask_result


def main():
    results = {
        "pdf": PDF_PATH.name,
        "question_1": QUESTION_1,
        "question_2": QUESTION_2,
        "baseline_params": BASELINE,
    }

    def save():
        RESULTS_PATH.write_text(
            json.dumps(results, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    print("== Baseline: ingest + Q1 + Q2", flush=True)
    reset_qdrant()
    with Server(BASELINE):
        results["baseline_ingest"] = ingest()
        results["baseline_q1"] = http_json(
            "POST", "/ask", {"question": QUESTION_1}
        )
        results["baseline_q2"] = http_json(
            "POST", "/ask", {"question": QUESTION_2}
        )
    save()
    print("baseline chunks:", results["baseline_ingest"], flush=True)

    print("== Experiment 1: Temperature", flush=True)
    results["temperature"] = {}
    for value in ["0.0", "0.2", "0.8"]:
        params = dict(BASELINE, TEMPERATURE=value)
        results["temperature"][value] = run_ask(params)
        save()
        print("temperature", value, "done", flush=True)

    print("== Experiment 2: TOP_K", flush=True)
    results["top_k"] = {}
    for value in ["1", "4", "8"]:
        params = dict(BASELINE, TOP_K=value)
        results["top_k"][value] = run_ask(params)
        save()
        print("top_k", value, "done", flush=True)

    print("== Experiment 3: Chunk Size (overlap 20)", flush=True)
    results["chunk_size"] = {}
    for value in ["50", "100", "120"]:
        params = dict(BASELINE, CHUNK_SIZE=value, CHUNK_OVERLAP="20")
        ingest_result, ask_result = run_ingest_and_ask(params)
        results["chunk_size"][value] = {
            "ingest": ingest_result,
            "ask": ask_result,
        }
        save()
        print("chunk_size", value, ingest_result, flush=True)

    print("== Experiment 4: Chunk Overlap (size 100)", flush=True)
    results["chunk_overlap"] = {}
    for value in ["0", "20", "40"]:
        params = dict(BASELINE, CHUNK_SIZE="100", CHUNK_OVERLAP=value)
        ingest_result, ask_result = run_ingest_and_ask(params)
        results["chunk_overlap"][value] = {
            "ingest": ingest_result,
            "ask": ask_result,
        }
        save()
        print("chunk_overlap", value, ingest_result, flush=True)

    print("Selesai. Hasil:", RESULTS_PATH, flush=True)


if __name__ == "__main__":
    main()
