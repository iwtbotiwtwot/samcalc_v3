"""Duck Research and Duck Native share a study format and the GEN7 runner."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile

from . import archive, essential, native as slc

NAMES = "ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE".split()
VERSION = "0.5.0"


def file(name):
    path = Path(name).expanduser().resolve()
    if not path.is_file():
        raise ValueError(f"File not found: {path}")
    return path


def options(native):
    name = "native" if native else "research"
    p = argparse.ArgumentParser(prog="duck-" + name, description=f"Duck {name.title()} | Try demo first.")
    p.add_argument("--version", action="version", version=f"Duck {name.title()} {VERSION}")
    commands = p.add_subparsers(dest="action", required=True)
    for action in ("publish", "search", "import", "continue"):
        commands.add_parser(action, help="Duck Research Exchange · " + action)
    commands.add_parser("calc", help="use SAMcalc directly, e.g. calc 'sqrt(2)'")
    commands.add_parser("setup", help="set the shared workspace and model")
    doctor = commands.add_parser("doctor", help="check local prerequisites")
    demo = commands.add_parser("demo", help="create an offline example with persistent reports")
    demo.add_argument("--workspace")
    verify = commands.add_parser("verify", help="compare retained files with the local manifest")
    verify.add_argument("folder", type=Path)
    replay = commands.add_parser("replay", help="recalculate a trusted study's logged SAMcalc expressions")
    replay.add_argument("folder", type=Path)
    start = commands.add_parser("start", help="plan or launch a study")
    start.add_argument("question", nargs="?")
    start.add_argument("--target", help="read the question from this file")
    start.add_argument("--workspace")
    start.add_argument("--peers", type=int, default=2)
    start.add_argument("--mode", choices=("auto","review","discovery"), default="auto",
                       help="Review stops when peers finish. Auto recognizes Run_117R and DRX-000117R folders.")
    start.add_argument("--peer-output-limit", type=int, help="Stop each local peer at this observed output token threshold")
    start.add_argument("--seconds", type=int, default=300)
    start.add_argument("--grace", type=int, default=300, help="seconds for closing reports")
    start.add_argument("--role", action="append", default=[], metavar="ONE=FOCUS")
    start.add_argument("--model")
    start.add_argument("--effort", choices=["low","medium","high","xhigh","max","ultra"], default="high")
    start.add_argument("--read", action="append", default=[], metavar="FILE")
    start.add_argument("--briefing")
    start.add_argument("--method")
    start.add_argument("--resources", help="trusted GEN7 machine and processor assignments")
    start.add_argument("--web", action="store_true", help="enable web search")
    start.add_argument("--plan", action="store_true", help="local preview without launching anything")
    if native:
        menu = commands.add_parser("menu", help="verify the engine and search its operations")
        menu.add_argument("query", nargs="?", default="")
        for cmd in (doctor, menu, start):
            cmd.add_argument("--engine", metavar="DIR", help="trusted SLC installation (or DUCK_ENGINE)")
        start.add_argument("--menu-file", help="custom operation or group list for peers")
        start.add_argument("--engine-memory", type=int, default=16, metavar="GIB")
        start.add_argument("--helper-memory", type=int, default=6, metavar="GIB")
        start.add_argument("--namespace", default="SAM_land")
    return p


def prepare(args, native):
    workspace, model = essential.settings()
    if args.workspace:
        workspace = Path(args.workspace).expanduser().resolve()
    if args.action == "demo":
        return workspace, dict(edition="Offline exercise", peers=NAMES[:2], seconds=10, grace=5,
            roles={"ONE": "Compare opposite directions", "TWO": "Check every record"},
            model="scripted", effort="high", web=False, files={}, readings=[], engine=None,
            question=(essential.EXAMPLE / "target.md").read_text().strip())
    if args.question and args.target:
        raise ValueError("Supply a question or --target, not both.")
    question = file(args.target).read_text() if args.target else args.question
    if question is None:
        question = essential.ask("What would you like to investigate?")
    if not question.strip() or not 1 <= args.peers <= 12 or args.seconds < 10 or args.grace < 1:
        raise ValueError("Supply a question, 1–12 peers, at least 10 seconds and positive closing time.")
    if args.peer_output_limit is not None and args.peer_output_limit <= 0:
        raise ValueError("Supply a positive per-peer output limit.")
    import runpy
    mode = runpy.run_path(str(essential.RUNNER))["select_mode"](args.mode,args.target,workspace)
    names = NAMES[:args.peers]
    roles = {}
    for spec in args.role:
        key, _, value = spec.partition("=")
        key = key.strip().upper()
        if key not in names or not value.strip() or key in roles:
            raise ValueError("Give each assigned peer one focus, e.g. --role 'ONE=Derive the formula'.")
        roles[key] = value.strip()
    files = {key: str(file(getattr(args, key))) for key in ("briefing","method","resources") if getattr(args,key)}
    engine = None
    if native:
        if min(args.engine_memory, args.helper_memory) < 1 or not args.namespace.strip():
            raise ValueError("Supply positive memory budgets and a namespace.")
        if args.menu_file:
            files["menu"] = str(file(args.menu_file))
        root = args.engine or os.getenv("DUCK_ENGINE")
        engine = dict(root=str(Path(root).expanduser().resolve()) if root else None,
                      memory=args.engine_memory, helper=args.helper_memory, namespace=args.namespace)
    return workspace, dict(edition="Native" if native else "Research", peers=names, roles=roles,
        mode=mode, peer_output_limit=args.peer_output_limit,
        seconds=args.seconds, grace=args.grace, model=args.model or model, effort=args.effort, web=args.web,
        question=question.strip(), files=files, readings=[str(file(f)) for f in args.read], engine=engine)


def execute(workspace, study, demo):
    workspace.mkdir(parents=True, exist_ok=True, mode=0o700)
    job = Path(tempfile.mkdtemp(prefix=datetime.now().strftime("%Y%m%d-%H%M%S-"), dir=workspace))
    print("Study folder:", job, flush=True)
    archive.dump(job / "study.json", study)
    (job / "target.md").write_text(study["question"] + "\n")
    cmd = [sys.executable, str(essential.RUNNER), "--essential", "--study", str(job / "study.json"),
           "-t", str(job / "target.md"), "-a", str(essential.BASE / "AGENTS.starter.md"),
           "-s", str(study["seconds"]), "-p", str(len(study["peers"])), "--grace", str(study["grace"]),
           "-m", study["model"], "-e", study["effort"], "-y"]
    cmd.extend(["--mode",study.get("mode","discovery")])
    if study.get("peer_output_limit"):
        cmd.extend(["--peer-output-limit",str(study["peer_output_limit"])])
    if not study["web"]:
        cmd.append("--no-web")
    for key, source in study["files"].items():
        path = job / (key + Path(source).suffix)
        shutil.copyfile(source, path)
        if key != "menu":
            cmd.extend(["--" + key, str(path)])
    for source in study["readings"]:
        cmd.extend(["-r", source])
    engine = study["engine"]
    if engine:
        menu = study["files"].get("menu")
        selection = str(job / ("menu" + Path(menu).suffix)) if menu else "full"
        cmd.extend(["--engine", engine["root"], "--engine-memory", str(engine["memory"]),
                    "--helper-memory", str(engine["helper"]), "--namespace", engine["namespace"], "--menu", selection])
    else:
        cmd.extend(["--menu", "none"])
    env = None
    if demo:
        peer = job / "scripted-peer"
        peer.write_text("#!/bin/sh\nexec " + shlex.join([sys.executable, str(essential.EXAMPLE / "peer")]) + ' "$@"\n')
        peer.chmod(0o700)
        env = dict(PATH=os.environ["PATH"], HOME=str(job), CODEX_HOME=str(job), DUCK_CODEX=str(peer),
                   DUCK_SKILLS=str(job / "skills"), PYTHONDONTWRITEBYTECODE="1", LANG="C.UTF-8")
    code = 130
    try:
        code = subprocess.call(cmd, cwd=job, env=env, stdin=subprocess.DEVNULL if demo else None,
                               stdout=subprocess.DEVNULL if demo else None)
    finally:
        if demo:
            peer.unlink(missing_ok=True)
        results = archive.finish(job, code)
    if demo:
        for row in results:
            print(row["peer"], row["summary"])
        if len(results) != 2:
            raise ValueError("The offline exercise did not return both entries.")
    if engine and not code:
        info = job / "native.json"
        outcome = json.loads(info.read_text()).get("outcome", {}) if info.exists() else {}
        if outcome.get("status") != "COMPLETE" or outcome.get("resource_release") != "PASS" or outcome.get("services_still_active"):
            raise ValueError("Check the engine outcome and resource release in the study folder.")
    return code


def main(argv=None, native=False):
    p = options(native)
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] in {"publish", "search", "import", "continue"}:
        if __package__:
            from . import exchange
        else:
            import exchange
        return exchange.main(argv)
    if not argv:
        p.print_help()
        return 0
    if argv[0] == "calc":
        return essential.main(argv)
    args = p.parse_args(argv)
    try:
        if args.action == "replay":
            archive.replay(args.folder.expanduser().resolve(), essential.CALC / "samcalc_v4_3.py")
            return 0
        if args.action == "verify":
            archive.verify(args.folder.expanduser().resolve())
            return 0
        if args.action == "setup":
            return essential.main(["setup"])
        if args.action in ("doctor","menu"):
            if args.action == "doctor":
                essential.doctor()
            if native:
                root = slc.engine_path(args.engine)
                if args.action == "doctor":
                    import runpy
                    engine = runpy.run_path(str(essential.RUNNER))["Engine"](root, 16, 6, "SAM_land")
                    engine.preflight()
                    print(engine.label(), "passed default service and engine checks. No job started.")
                else:
                    slc.inspect(root, args.query)
            return 0
        workspace, study = prepare(args, native)
        if args.action == "demo":
            print("Two scripted peers, ten seconds. No model or SLC job. Reports will be retained.")
            return execute(workspace, study, True)
        print("Workspace:", workspace)
        print(json.dumps(study, indent=2, ensure_ascii=False))
        if args.plan:
            print("Preview only. No peers, engine or remote checks started.")
            return 0
        if not study["model"]:
            raise ValueError("Choose a supported --model or run setup.")
        if native:
            slc.engine_path(study["engine"]["root"])
        ok, message = essential.check_login()
        if not ok:
            raise ValueError(message)
        if "resources" in study["files"]:
            print("Check this resource file. Remote machines may receive files and run commands over SSH.")
            print(Path(study["files"]["resources"]).read_text())
        print("Peers may run commands and share inputs with Codex. Model charges may apply.")
        if input("Type yes to start: ").strip().lower() != "yes":
            print("Cancelled.")
            return 0
        return execute(workspace, study, False)
    except (EOFError, KeyboardInterrupt):
        return 130
    except (ValueError, KeyError, OSError, subprocess.SubprocessError) as exc:
        print(f"Duck: {exc}", file=sys.stderr)
        return 1
