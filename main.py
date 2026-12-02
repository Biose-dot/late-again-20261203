import os

# ENTRY adalah excuse satu baris untuk terlambat ke kantor:
# kereta dan bus tepat waktu, lalu seekor merpati mencuri badge kantor.
# Harus tetap dalam gate 1-159 karakter.
ENTRY = "My train arrived on time, my bus arrived on time, then a pigeon stole my office badge and I spent 20 minutes negotiating its return."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # ENTRY ditulis apa adanya ke entry.txt di dalam MAKEFUN_OUTPUT_DIR
    # (fallback /output), karena grader berjalan dari CWD read-only
    # sehingga path output wajib dari environment.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
