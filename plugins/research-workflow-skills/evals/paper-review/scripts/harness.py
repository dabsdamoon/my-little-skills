"""Mechanical steps of the paper-review evaluation loop. No model runs here.

  harness.py prompt <role> --fixture F --run-dir R [--skill-dir S] [--render-command C]
      Print the model for the role (from roles.json) and write the filled prompt to R/<role>.prompt.md.
  harness.py judging <judge-dir> --facts facts.md --rubric rubric.md name=path.pdf ...
      Copy the manuscripts under shuffled labels, with facts and rubric, and write the filled judge
      prompt. The label key is written beside the folder, never inside it.
  harness.py tally <judge-dir> [<judge-dir> ...]
      Read each judge's scores.json and its key, and print one row per manuscript.
  harness.py log <runs.jsonl> --role ROLE --model M --tokens N --seconds S --note TEXT
      Append one run record.
"""
import argparse
import json
import random
import shutil
import string
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROLES = json.loads((ROOT / "roles.json").read_text())["roles"]


def fill(template: str, values: dict[str, str]) -> str:
    for key, value in values.items():
        template = template.replace("{" + key + "}", value)
    return template


def cmd_prompt(args: argparse.Namespace) -> None:
    role = ROLES[args.role]
    run_dir = Path(args.run_dir).resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    text = fill((ROOT / role["prompt"]).read_text(), {
        "FIXTURE": str(Path(args.fixture).resolve()),
        "RUN_DIR": str(run_dir),
        "SKILL_DIR": str(Path(args.skill_dir).resolve()) if args.skill_dir else "",
        "RENDER_COMMAND": args.render_command or "",
    })
    out = run_dir / f"{args.role}.prompt.md"
    out.write_text(text)
    print(json.dumps({"role": args.role, "model": role["model"], "runs": role["runs"], "prompt_file": str(out)}))


def cmd_judging(args: argparse.Namespace) -> None:
    judge_dir = Path(args.judge_dir).resolve()
    judge_dir.mkdir(parents=True)
    sources = dict(item.split("=", 1) for item in args.manuscripts)
    labels = random.sample(string.ascii_uppercase, len(sources))
    key = dict(zip(sorted(labels), random.sample(list(sources), len(sources))))
    for label, name in key.items():
        shutil.copyfile(sources[name], judge_dir / f"{label}.pdf")
    shutil.copyfile(args.facts, judge_dir / "facts.md")
    shutil.copyfile(args.rubric, judge_dir / "rubric.md")
    Path(f"{judge_dir}-key.json").write_text(json.dumps(key, indent=1))
    prompt = fill((ROOT / ROLES["judge"]["prompt"]).read_text(), {
        "COUNT": str(len(key)),
        "JUDGE_DIR": str(judge_dir),
        "FILES": ", ".join(f"{label}.pdf" for label in key),
    })
    Path(f"{judge_dir}-prompt.md").write_text(prompt)
    print(json.dumps({"model": ROLES["judge"]["model"], "prompt_file": f"{judge_dir}-prompt.md"}))


def cmd_tally(args: argparse.Namespace) -> None:
    rows: dict[str, list[tuple[list[int], int]]] = {}
    for judge_dir in args.judge_dirs:
        key = json.loads(Path(f"{Path(judge_dir).resolve()}-key.json").read_text())
        result = json.loads((Path(judge_dir) / "scores.json").read_text())
        for label, name in key.items():
            rows.setdefault(name, []).append((result["scores"][label], result.get("factual_errors", {}).get(label, 0)))
    print("| Manuscript | " + " | ".join(f"Judge {i + 1}" for i in range(len(args.judge_dirs))) + " | Mean total | Errors |")
    print("|---|" + "---|" * (len(args.judge_dirs) + 2))
    for name, results in sorted(rows.items(), key=lambda item: -sum(sum(s) for s, _ in item[1])):
        cells = [f"{'/'.join(map(str, scores))} = {sum(scores)}" for scores, _ in results]
        mean = sum(sum(scores) for scores, _ in results) / len(results)
        print(f"| {name} | " + " | ".join(cells) + f" | {mean:.1f} | {sum(e for _, e in results)} |")


def cmd_log(args: argparse.Namespace) -> None:
    record = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "role": args.role, "model": args.model,
              "tokens": args.tokens, "seconds": args.seconds, "note": args.note}
    with Path(args.runs).open("a") as handle:
        handle.write(json.dumps(record) + "\n")


parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = parser.add_subparsers(dest="command", required=True)
p = sub.add_parser("prompt")
p.add_argument("role", choices=sorted(ROLES))
p.add_argument("--fixture", required=True)
p.add_argument("--run-dir", required=True)
p.add_argument("--skill-dir")
p.add_argument("--render-command")
p.set_defaults(func=cmd_prompt)
p = sub.add_parser("judging")
p.add_argument("judge_dir")
p.add_argument("--facts", required=True)
p.add_argument("--rubric", required=True)
p.add_argument("manuscripts", nargs="+")
p.set_defaults(func=cmd_judging)
p = sub.add_parser("tally")
p.add_argument("judge_dirs", nargs="+")
p.set_defaults(func=cmd_tally)
p = sub.add_parser("log")
p.add_argument("runs")
p.add_argument("--role", required=True)
p.add_argument("--model", required=True)
p.add_argument("--tokens", type=int, required=True)
p.add_argument("--seconds", type=int, required=True)
p.add_argument("--note", default="")
p.set_defaults(func=cmd_log)
args = parser.parse_args()
args.func(args)
