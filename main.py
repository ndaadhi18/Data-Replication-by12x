import os
from src.pipeline import run_pipeline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

file_paths = [
    os.path.join(DATA_DIR, "LoanRecovery_Dec2025.xlsx"),
    os.path.join(DATA_DIR, "LoanRecovery_Jan2026.xlsx"),
    os.path.join(DATA_DIR, "LoanRecovery_Feb2026.xlsx"),
    os.path.join(DATA_DIR, "LoanRecovery_Mar2026.xlsx"),
    os.path.join(DATA_DIR, "LoanRecovery_Apr2026.xlsx"),
]

months = ["Dec2025", "Jan2026", "Feb2026", "Mar2026", "Apr2026"]


run_pipeline(file_paths, months)

