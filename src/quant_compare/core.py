import json
import os
import re

QUANT_BITS = {
    "q2_k": 2.6, "q3_k_s": 3.4, "q3_k_m": 3.9, "q3_k_l": 4.3,
    "q4_0": 4.5, "q4_1": 5.0, "q4_k_s": 4.6, "q4_k_m": 4.8,
    "q5_0": 5.5, "q5_1": 6.0, "q5_k_s": 5.5, "q5_k_m": 5.7,
    "q6_k": 6.6, "q8_0": 8.5, "f16": 16.0, "bf16": 16.0, "f32": 32.0,
}


def infer_quant(path):
    name = os.path.basename(path).lower()
    match = re.search(r"(?<![a-z0-9])(q[2-8](?:_[01]|_k_[sml]|_k)?|bf16|f16|f32)(?![a-z0-9])", name)
    return match.group(1) if match else "unknown"


def compare_files(paths):
    rows = []
    for path in paths:
        size = os.path.getsize(path)
        quant = infer_quant(path)
        bits = QUANT_BITS.get(quant)
        rows.append({
            "path": path,
            "file": os.path.basename(path),
            "quantization": quant,
            "size_bytes": size,
            "size_gib": size / (1024 ** 3),
            "estimated_bits_per_weight": bits,
        })
    rows.sort(key=lambda x: x["size_bytes"])
    return rows


def merge_benchmarks(file_rows, benchmark_reports):
    by_name = {}
    for report in benchmark_reports:
        name = str(report.get("name") or report.get("model") or "").lower()
        by_name[name] = report.get("summary", report)
    merged = []
    for row in file_rows:
        result = dict(row)
        stem = row["file"].lower()
        for name, summary in by_name.items():
            if name and (name in stem or stem.startswith(name)):
                result["tokens_per_second"] = summary.get("tokens_per_second_mean", summary.get("tokens_per_second"))
                result["ttft_seconds"] = summary.get("ttft_p50", summary.get("ttft_seconds"))
        merged.append(result)
    return merged


def markdown_table(rows):
    lines = ["| File | Quant | Size GiB | Est. bits | Tokens/s | TTFT s |", "| --- | --- | ---: | ---: | ---: | ---: |"]
    for row in rows:
        tps = row.get("tokens_per_second")
        ttft = row.get("ttft_seconds")
        lines.append("| {} | {} | {:.2f} | {} | {} | {} |".format(
            row["file"], row["quantization"], row["size_gib"],
            "unknown" if row.get("estimated_bits_per_weight") is None else "{:.1f}".format(row["estimated_bits_per_weight"]),
            "-" if tps is None else "{:.2f}".format(tps),
            "-" if ttft is None else "{:.3f}".format(ttft)))
    return "\n".join(lines)


def load_reports(paths):
    return [json.load(open(path, encoding="utf-8")) for path in paths]
