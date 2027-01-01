"""Friendly Linux entry point for the Duck runner. No services start on import."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

BASE = Path(__file__).resolve().parent
RUNNER = BASE / "duck"
EXAMPLE = BASE / "example" if (BASE / "example").is_dir() else BASE.parent / "examples/first-investigation"
CALC = BASE / "calculator" if (BASE / "calculator").is_dir() else BASE.parent / "SAMcalc"
VERSION = "1.3.0"


def settings_file():
    return Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config") / "sam-duck/settings.json"


def settings():
    saved = settings_file()
    data = json.loads(saved.read_text()) if saved.exists() else {}
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object in {saved}")
    workspace = data.get("workspace", str(Path.home() / "Duck"))
    model = os.getenv("DUCK_MODEL") or data.get("model", "")
    if not isinstance(workspace, str) or not workspace.strip() or not isinstance(model, str):
        raise ValueError(f"Check workspace and model in {saved}")
    return Path(workspace).expanduser().resolve(), model


def ask(label, default=""):
    suffix = f" [{default}]" if default else ""
    return input(label + suffix + ": ").strip() or str(default)


def check_login():
    program = shutil.which(os.environ.get("DUCK_CODEX", "codex"))
    if not program:
        return False, "Install the Codex CLI to run live peers."
    try:
        status = subprocess.run([program, "login", "status"], timeout=10,
                                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return False, "Could not check Codex. Try codex login status."
    if status.returncode:
        return False, "Check your account with codex login status or run codex login."
    return True, "Codex reports a signed-in account."


def doctor():
    workspace, model = settings()
    print("Duck Essential", VERSION, " |  Python", sys.version.split()[0])
    if not sys.platform.startswith("linux"):
        print("This release targets Linux.")
        return 1
    sys.stdout.flush()
    for tool in (RUNNER, CALC / "samcalc_v4_3.py"):
        subprocess.run([sys.executable, str(tool), "--version"], check=True)
    if not all((EXAMPLE / f).is_file() for f in ("demo.py", "measure.py", "target.md", "peer")):
        raise ValueError("Demo files missing. Reinstall the wheel.")
    print("Offline tools ready. Try duck demo.")
    print("Workspace:", workspace)
    if not workspace.is_dir() or not os.access(workspace, os.W_OK | os.X_OK):
        print("Choose a writable workspace with duck setup.")
    print("Live model:", model or "choose one at start or during setup")
    print(check_login()[1])
    if not shutil.which("pdftotext"):
        print("Optional PDF text extraction unavailable. Install poppler-utils for PDF search.")
    return 0


def setup(args):
    workspace, model = settings()
    print("Choose where to save questions, peer notes and reports.")
    folder = args.workspace or (str(workspace) if args.defaults else ask("Workspace", workspace))
    if args.model is not None:
        model = args.model
    elif not args.defaults:
        model = ask("Codex model name (optional for offline use)", model)
    workspace = Path(folder).expanduser().resolve()
    workspace.mkdir(parents=True, exist_ok=True, mode=0o700)
    if not os.access(workspace, os.W_OK | os.X_OK):
        raise ValueError(f"Cannot write to {workspace}")
    path = settings_file()
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as tmp:
        json.dump(dict(workspace=str(workspace), model=model.strip()), tmp, indent=2)
        tmp.write("\n")
    os.replace(tmp.name, path)
    print("Settings saved in", path)
    return doctor()


def investigate(args):
    workspace, default_model = settings()
    wizard = args.question is None
    question = (args.question or ask("What would you like to investigate?")).strip()
    if not question:
        raise ValueError("Enter a question.")
    peers = args.peers if args.peers is not None else int(ask("Number of peers", 2)) if wizard else 2
    seconds = args.seconds if args.seconds is not None else int(ask("Work window in seconds", 300)) if wizard else 300
    if not (1 <= peers <= 12 and seconds >= 10):
        raise ValueError("Choose 1 to 12 peers and at least 10 seconds.")
    model = args.model or default_model
    if not model and not args.plan:
        model = ask("Codex model name supported by your account")
        if not model:
            raise ValueError("Specify a model with --model or use --plan to preview offline.")
    readings = list(args.read)
    if wizard and not readings:
        extra = ask("Optional reading file (Enter to skip)")
        if extra:
            readings.append(extra)
    files = [Path(f).expanduser().resolve() for f in readings]
    for f in files:
        if not f.is_file():
            raise ValueError(f"Expected a reading file at {f}")
    print("\nQuestion:", question)
    print(f"{peers} peer(s) | {seconds} seconds of work plus reading and closing | model: {model or 'unset'}")
    print("SAMcalc available to every peer | web search off | native engine off")
    print("Workspace:", workspace)
    for f in files:
        print("Share:", f)
    if args.plan:
        print("Preview only. No jobs started or files created.")
        return 0
    ok, message = check_login()
    if not ok:
        raise ValueError(message)
    print("Live peers can execute commands and send inputs to Codex. Account charges may apply.")
    if input("Start this investigation? Type yes to continue: ").strip().lower() != "yes":
        print("Cancelled. No peers started.")
        return 0
    workspace.mkdir(mode=0o700, parents=True, exist_ok=True)
    job = Path(tempfile.mkdtemp(prefix=datetime.now().strftime("%Y%m%d-%H%M%S-"), dir=workspace))
    target = job / "target.md"
    target.write_text(question + "\n", encoding="utf-8")
    cmd = [sys.executable, str(RUNNER), "--essential", "-t", str(target),
           "-a", str(BASE / "AGENTS.starter.md"), "--no-web", "--menu", "none",
           "-s", str(seconds), "-p", str(peers), "-m", model, "-e", "high", "-y"]
    for f in files:
        cmd.extend(["-r", str(f)])
    print("Investigation folder:", job, flush=True)
    code = subprocess.call(cmd, cwd=job)
    if code == 0:
        if __package__:
            from . import exchange
        else:
            import exchange
        try:
            docs = exchange.collect(job)
            index = job / "RESULTS_INDEX.md"
            if not index.exists():
                index.write_text(docs["RESULTS_INDEX.md"])
            (job / "SUMMARY.md").write_text(
                "# Investigation summary\n\n" + question + "\n\n" +
                f"{peers} peers scheduled. [Read the results](RESULTS_INDEX.md)\n\n" +
                docs["RESULTS_INDEX.md"][:1000])
        except (ValueError, OSError) as exc:
            print("Could not consolidate the study:", exc, file=sys.stderr)
    return code


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] in (["pi-job"],["disk-mul"]):
        return subprocess.call([sys.executable,"-IB",str(CALC/"samcalc_v4_3.py"),*argv])
    if argv[:1] == ["yc"]:
        import os as env
        binary=env.environ.get("DUCK_YC","")
        if not env.path.isabs(binary): raise SystemExit("Set DUCK_YC to the absolute path of your y-cruncher executable.")
        print("External engine · y-cruncher",file=sys.stderr)
        return subprocess.call([binary,*argv[1:]])
    if argv and argv[0] in {"publish", "search", "import", "continue"}:
        if __package__:
            from . import exchange
        else:
            import exchange
        return exchange.main(argv)
    parser = argparse.ArgumentParser(prog="duck", description="Duck Essential | Start with duck demo for a free offline investigation.")
    parser.add_argument("--version", action="version", version=f"Duck Essentials {VERSION}")
    sub = parser.add_subparsers(dest="command")
    for action in ("publish", "search", "import", "continue"):
        sub.add_parser(action, help="Duck Research Exchange · " + action)
    init = sub.add_parser("setup", help="choose a workspace and optional live model")
    init.add_argument("--defaults", action="store_true", help="accept defaults without prompting")
    init.add_argument("--workspace")
    init.add_argument("--model")
    sub.add_parser("doctor", help="check the installation and Codex login status")
    sub.add_parser("demo", help="run an offline exercise with two scripted peers")
    sub.add_parser("calc", help="use SAMcalc, e.g. duck calc 'sqrt(2)'")
    start = sub.add_parser("start", help="plan or start an investigation")
    start.add_argument("question", nargs="?")
    start.add_argument("--peers", type=int, help="1 to 12 (default 2)")
    start.add_argument("--seconds", type=int, help="work window (default 300)")
    start.add_argument("--model", help="a model supported by your Codex account")
    start.add_argument("--read", action="append", default=[], metavar="FILE", help="share one file, repeat for more")
    start.add_argument("--plan", action="store_true", help="preview without running peers")
    sub.add_parser("ui", help="open Duck Essentials (default), including guide, guess and ask")
    if not argv or argv[0] in {"ui", "guess", "guide", "ask", "--private", "--no-ai"}:
        return subprocess.call([sys.executable, "-IB", str(BASE / "ui/desk.py"),
                                *(argv[1:] if argv[:1] == ["ui"] else argv)])
    if argv[0] == "--demo":
        argv[0] = "demo"
    if argv[0] == "calc":
        rest = argv[1:]
        if rest and not rest[0].startswith("--"):
            rest[0] = "--calc=" + rest[0]
        return subprocess.call([sys.executable, str(CALC / "samcalc_v4_3.py"), *(rest or ["--help"])])
    if argv[0] not in sub.choices and not argv[0].startswith("-"):
        argv.insert(0, "start")
    args = parser.parse_args(argv)
    try:
        if args.command == "demo":
            print("Can two journeys reach the same wheel position? Peer ONE compares two journeys. "
                  "Peer TWO checks all possible four-digit records.", flush=True)
            result = subprocess.call([sys.executable, str(EXAMPLE / "demo.py")])
            if result == 0:
                print("The wheel alone loses direction. Adding a quarter-turn dial "
                      "distinguishes every record. Try the calc or start --plan commands next.")
            return result
        if args.command == "doctor":
            return doctor()
        if args.command == "setup":
            return setup(args)
        return investigate(args)
    except (EOFError, KeyboardInterrupt):
        print("\nInterrupted.", file=sys.stderr)
        return 130
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Duck: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
