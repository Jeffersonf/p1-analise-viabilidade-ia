"""Script auxiliar para executar prompts protótipos do P1 com casos fictícios."""

import argparse
import json
import os
from pathlib import Path
import sys
import time

from dotenv import load_dotenv
from google import genai

ROOT_DIR = Path(__file__).resolve().parent.parent


def run_prompt_on_cases(
    prompt_path: Path,
    cases_path: Path,
    output_path: Path,
    model_override: str | None = None,
) -> None:
    load_dotenv(ROOT_DIR / ".env")
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
    if not api_key:
        print("Erro: defina GEMINI_API_KEY no arquivo .env antes de executar.", file=sys.stderr)
        sys.exit(1)

    model = model_override or os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")
    max_tokens = int(os.getenv("LLM_MAX_OUTPUT_TOKENS", "1200"))
    temperature = float(os.getenv("LLM_TEMPERATURE", "0.2"))
    thinking_level = os.getenv("LLM_THINKING_LEVEL", "low")

    template = prompt_path.read_text(encoding="utf-8")
    cases = json.loads(cases_path.read_text(encoding="utf-8"))

    client = genai.Client(api_key=api_key)
    lines = [
        f"# Resultados — `{prompt_path.name}`",
        "",
        f"- **Modelo:** `{model}` (`temperature={temperature}`, `thinking_level={thinking_level}`, `max_output_tokens={max_tokens}`)",
        f"- **Casos executados:** {len(cases)} (100% fictícios)",
        "",
    ]

    try:
        for case in cases:
            cid = case["id"]
            ctype = case["tipo"]
            msg = case["mensagem"]
            filled_prompt = template.replace("{mensagem}", msg)

            t0 = time.monotonic()
            try:
                interaction = client.interactions.create(
                    model=model,
                    input=filled_prompt,
                    generation_config={
                        "max_output_tokens": max_tokens,
                        "temperature": temperature,
                        "thinking_level": thinking_level,
                    },
                    timeout=30.0,
                )
                elapsed_ms = int((time.monotonic() - t0) * 1000)
                output_text = (interaction.output_text or "").strip()
                tokens = getattr(getattr(interaction, "usage", None), "total_tokens", None)
                status = getattr(interaction, "status", "unknown")
            except Exception as exc:
                elapsed_ms = int((time.monotonic() - t0) * 1000)
                output_text = f"[ERRO NA EXECUÇÃO: {type(exc).__name__}]"
                tokens = None
                status = "error"

            print(f"[{cid}] {ctype} -> status={status} ({elapsed_ms} ms, tokens={tokens})")
            lines.extend(
                [
                    f"## Caso {cid} — {ctype}",
                    "",
                    f"**Mensagem fictícia:** {msg}",
                    "",
                    f"**Metadados:** `status={status}`, `duration_ms={elapsed_ms}`, `total_tokens={tokens}`",
                    "",
                    "**Resposta obtida:**",
                    "```text",
                    output_text,
                    "```",
                    "",
                ]
            )
    finally:
        client.close()

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nResultados salvos em: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Executor de experimentos de prompt do P1.")
    parser.add_argument("--prompt", required=True, help="Caminho para o arquivo de prompt.")
    parser.add_argument("--cases", required=True, help="Caminho para o JSON de casos fictícios.")
    parser.add_argument("--out", required=True, help="Caminho para o Markdown de saída.")
    parser.add_argument("--model", default=None, help="Sobrescreve o modelo.")
    args = parser.parse_args()

    run_prompt_on_cases(
        prompt_path=Path(args.prompt),
        cases_path=Path(args.cases),
        output_path=Path(args.out),
        model_override=args.model,
    )


if __name__ == "__main__":
    main()
