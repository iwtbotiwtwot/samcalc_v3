"""Pinned local model and runtime identities for CPU translation."""
import os, hashlib, functools
from pathlib import Path

BASE=Path.home()/'.local/share/duck'
MODEL=Path(os.getenv('DI_MODEL',BASE/'models/Qwen3-8B-Q4_K_M.gguf')).resolve()
RUNTIME=Path(os.getenv('DI_RUNTIME',BASE/'runtime/b11559/llama-b11559')).resolve()
EXE=RUNTIME/'llama-completion'
SHA='d98cdcbd03e17ce47681435b5150e34c1417f50b5c0019dd560e4882c5745785'
BIN='7119bef261611b26f326f7c4da4dc3fdeb7bb28e2faf1ec392bda7b21215ef52'

@functools.lru_cache(maxsize=4)
def verify(path,identity,expected):
    with path.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=expected:
            raise ValueError(f'identity mismatch {path}')
