from pathlib import Path

path = Path("source/MusicLifeMac/UPnPClient.swift")
source = path.read_text()

replacements = [
    (
        "{ [weak self] message, context in",
        "{ [weak self] _, data, _ in",
    ),
    (
        "guard let data = message, let text = String(data: data, encoding: .utf8) else { return }",
        "guard let data, let text = String(data: data, encoding: .utf8) else { return }",
    ),
    (
        "completion: .contentProcessed { [weak self] error in",
        "completion: { [weak self] error in",
    ),
]

for old, new in replacements:
    if old not in source:
        raise SystemExit(f"Expected source fragment not found: {old}")
    source = source.replace(old, new, 1)

path.write_text(source)
print("Applied Network.framework callback signature compatibility fixes.")
