#!/bin/bash
# Runs the Duck against a stand-in for Codex: no tokens are spent, and the engine is left off.
# Checks the clockwork: reading list, reading gate, deadline cut, notes, closing turn, the single
# report beside the documents, and that a second run in the same folder does not read the first back in.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT      # removes only the folder this test made
cd "$T"
mkdir docs docs/notes
cd docs
echo "What is the target?" > target.md; echo "Briefing." > briefing.md; echo "Method." > method.md
echo "Rules of this run, for the peers." > AGENTS.md      # the run's own AGENTS.md, found beside the target
mkdir -p "$T/skills/demo"; printf -- '---\nname: demo-skill\ndescription: a skill of this machine\n---\nDo this.\n' > "$T/skills/demo/SKILL.md"
export DUCK_SKILLS="$T/skills"                # stands in for ~/.agents/skills
echo alpha > a.md; echo beta > notes/b.md; printf '# the reading\ndata a.md\nvolume: notes\n' > reading.txt
DUCK_CODEX="$HERE/fake_codex" "$HERE/../duck" -s 30 -p 3 -t target.md -r reading.txt -b briefing.md -M method.md \
    --grace 6 --menu none -y < /dev/null
[ "$(ls "$T"/docs/DUCK_REPORT_*.md | wc -l)" = 1 ]
F="$(ls "$T"/docs/DUCK_REPORT_*.md)"
R="$(ls -d "$T"/docs/duck_run_*)"
[ "$(ls "$R"/reading | wc -l)" = 2 ]            # a.md and notes/b.md, nothing else
grep -q "What is the target?" "$R"/transcripts/ONE/turn_01_reading.prompt.md   # the target is shown for reading the volume
grep -A1 "^VOLUMES, first" "$R"/transcripts/ONE/turn_01_reading.prompt.md | grep -q "02_b.md"
grep -A1 "^DATA, after the volumes" "$R"/transcripts/ONE/turn_01_reading.prompt.md | grep -q "01_a.md"
[ -s "$R"/peers/ONE/READING_NOTES.md ]                                          # and the peer kept reading notes
! grep -q "reading notes" "$F"                                                  # which are not part of the report
grep -q "READING_NOTES.md" "$R"/transcripts/ONE/turn_02_window.prompt.md
grep -q "ONE: search: 01_a.md  line 1: ...alpha... / hits by file: 01_a.md 1" "$F"   # peers can search the reading
# every call to Codex, first turn or resumed, switches this machine's skills off for the peer
[ "$(wc -l < "$R"/peers/ONE/.fake_argv)" -ge 3 ]
! grep -v -q -F 'skills.config=[{name=\"demo-skill\",enabled=false}' "$R"/peers/ONE/.fake_argv
grep -q '"name": "demo-skill"' "$R"/run.json
# the run's own AGENTS.md: copied byte for byte into the run folder, which every call names to Codex as the project
cmp -s AGENTS.md "$R"/AGENTS.md; [ -f "$R"/.duck_run ]
! grep -v -q -F 'project_root_markers=[\".duck_run\"]' "$R"/peers/ONE/.fake_argv
! grep -q -F 'project_doc_max_bytes=0' "$R"/peers/ONE/.fake_argv
grep -q "This run has its own AGENTS.md" "$R"/transcripts/ONE/turn_01_reading.prompt.md
# tokens: Codex reports a running total, so a peer's count is the latest figure and not the sum of them
python3 - "$R"/run.json <<'EOF'
import json, sys
r = json.load(open(sys.argv[1]))
one, two = r["peers"]["ONE"], r["peers"]["TWO"]
assert [u["input_tokens"] for u in one["usage_running_total_by_turn"]] == [100, 300], one   # reading, (window cut), closing
assert one["usage"]["input_tokens"] == 300 and not one["last_turn_stopped_not_in_usage"], one
assert two["last_turn_stopped_not_in_usage"], two                    # its closing turn was stopped: a real gap, and said so
assert one["commands"] == 1 and one["text_shown_bytes"] == 6, one    # what the reading line on the console is built from
assert r["usage_total"]["input_tokens"] == sum(p["usage"]["input_tokens"] for p in r["peers"].values()), r["usage_total"]
assert r["agents_md"]["how"] == "found beside the target" and "agents" in r["inputs_sha256"], r["agents_md"]
EOF
grep -q "ONE: closing line (stopped at deadline: True)" "$F"
grep -q "as it stood when the window closed" "$F"
grep -q "TWO: prompt carried notes: yes" "$F"
grep -q "THREE: closing line" "$F"
# second run, whole folder as reading: the target, briefing, method and the first run's output stay out
sleep 1
DUCK_CODEX="$HERE/fake_codex" "$HERE/../duck" -s 12 -p 1 -t target.md -r . -b briefing.md -M method.md -a none --no-web \
    --grace 5 --menu none -y < /dev/null > "$T/second.log"
R2="$(ls -d "$T"/docs/duck_run_* | tail -1)"
[ "$(ls "$R2"/reading | tr '\n' ' ')" = "01_a.md 02_reading.txt 03_b.md " ]
grep -q "written by earlier duck runs" "$T/second.log"
! grep -q "What is the target?" "$R2"/transcripts/ONE/turn_01_reading.prompt.md   # data only: the target comes with the window
grep -q "(target, briefing, method, AGENTS.md): AGENTS.md, briefing.md, method.md, target.md" "$T/second.log"
# -a none: no AGENTS.md goes to the peers, and Codex is told to load none
[ ! -e "$R2"/AGENTS.md ]; grep -q -F 'project_doc_max_bytes=0' "$R2"/peers/ONE/.fake_argv
! grep -q -F 'project_root_markers' "$R2"/peers/ONE/.fake_argv
grep -q '"agents_md": null' "$R2"/run.json
# --no-web: both of Codex's ways to the web are switched off on every call; without it, neither setting is passed
! grep -v -q -F '"web_search=\"disabled\"", "-c", "features.apps=false"' "$R2"/peers/ONE/.fake_argv
! grep -q -F 'web_search' "$R"/peers/ONE/.fake_argv
grep -q '"web_search_for_peers": "off (--no-web)"' "$R2"/run.json
# a reading list with a path that does not exist is refused before anything starts
printf 'data a.md\nvolume no_such_file.md\n' > bad.txt
if DUCK_CODEX="$HERE/fake_codex" "$HERE/../duck" -s 12 -p 1 -t target.md -r bad.txt --menu none -y < /dev/null > "$T/bad.log" 2>&1; then exit 1; fi
grep -q "no_such_file.md" "$T/bad.log"
# a resources file: each peer's session runs inside its own allowance of processors and memory (here: on this machine)
printf '# two peers on this machine\nONE here 0 1\nTWO  here  1-2  0.5\n' > resources.txt
DUCK_CODEX="$HERE/fake_codex" "$HERE/../duck" -s 12 -p 2 -t target.md -r a.md -a none -R resources.txt \
    --grace 5 --menu none -y < /dev/null > "$T/third.log"
R3="$(ls -d "$T"/docs/duck_run_* | tail -1)"
# a method.md beside the target that the command does not give is pointed out before the start; one that is given is not
grep -q "NOTE: method.md is in the target's folder and is not part of this run" "$T/third.log"
grep -q "add: -M method.md" "$T/third.log"
! grep -q "NOTE: method.md" "$T/second.log"
python3 - "$R3" <<'EOF'
import json, sys
rd = sys.argv[1]
one = [json.loads(l) for l in open(rd + "/peers/ONE/.fake_where")]
two = [json.loads(l) for l in open(rd + "/peers/TWO/.fake_where")]
assert all(w["processors"] == [0] and w["memory_max"] == str(1024 ** 3) for w in one), one
assert all(w["processors"] == [1, 2] and w["memory_max"] == str(512 * 1024 ** 2) for w in two), two
assert one[0]["unit"].startswith("duck-") and one[0]["unit"].endswith("-ONE-01.scope"), one[0]     # one allowance a turn
r = json.load(open(rd + "/run.json"))
assert r["resources"]["peers"]["TWO"] == {"machine": "here", "processors": "1-2", "threads": 2,
                                          "cores": r["resources"]["peers"]["TWO"]["cores"], "memory_bytes": 512 * 1024 ** 2}
EOF
grep -q "inside an allowance that is yours alone" "$R3"/transcripts/ONE/turn_01_reading.prompt.md
grep -q "inside an allowance that is yours alone" "$R3"/transcripts/ONE/turn_02_window.prompt.md
! grep -q "allowance" "$R"/transcripts/ONE/turn_01_reading.prompt.md        # no resources file: no such line
! grep -q "systemd-run" "$R"/log.jsonl; grep -q '"resources": null' "$R"/run.json
# nothing of the run is left inside an allowance afterwards (ONE's window turn and its child were cut at the deadline)
[ -z "$(systemctl --user list-units --no-legend --all "duck-$(basename "$R3" | sed 's/duck_run_//')-*" | head -1)" ]
# a peer with no line, and a processor the machine does not have, are refused before anything starts
if DUCK_CODEX="$HERE/fake_codex" "$HERE/../duck" -s 12 -p 3 -t target.md -R resources.txt --menu none -y < /dev/null > "$T/bad2.log" 2>&1; then exit 1; fi
grep -q "no line for THREE" "$T/bad2.log"
printf 'ONE here 0-4000 1\n' > resources_bad.txt
if DUCK_CODEX="$HERE/fake_codex" "$HERE/../duck" -s 12 -p 1 -t target.md -R resources_bad.txt --menu none -y < /dev/null > "$T/bad3.log" 2>&1; then exit 1; fi
grep -q "is given processors 0-4000" "$T/bad3.log"
# nor is a method.md that the run reads anyway, as a file of the reading list
DUCK_CODEX="$HERE/fake_codex" "$HERE/../duck" -s 12 -p 1 -t target.md -r method.md -a none --grace 5 --menu none -y \
    < /dev/null > "$T/fourth.log"
grep -q "^  method    (none)" "$T/fourth.log"; ! grep -q "NOTE: method.md" "$T/fourth.log"
# the engine's allowance: what the program finds short in a slice as a restart leaves it, and in one that is in place
# (the rule only; the engine is off in this test)
python3 - "$HERE/../duck" <<'EOF'
import importlib.machinery, importlib.util, sys
sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("duck_runner", sys.argv[1])
duck = importlib.util.module_from_spec(importlib.util.spec_from_loader("duck_runner", loader))
loader.exec_module(duck)
G = 1024 ** 3
lanes = [("the engine", [0, 2, 3, 4, 5, 6, 7], 16 * G), ("the engine's helper lane", [1, 8, 9, 10, 11, 12, 13], 6 * G)]
bare = {"AllowedCPUs": "", "MemoryMax": "infinity", "MemorySwapMax": "infinity"}     # 2026-11-15, after the restart
held = {"AllowedCPUs": "0-15", "MemoryMax": "22837624012", "MemorySwapMax": "0"}     # the same slice, in place
assert duck.allowance_short(bare, lanes) == ["it names no processors", "swap is not switched off",
                                             "it has no memory ceiling"], duck.allowance_short(bare, lanes)
assert duck.allowance_short(held, lanes) == []
assert duck.allowance_short(dict(held, AllowedCPUs="0-3 4-15"), lanes) == []          # ranges printed apart
narrow = duck.allowance_short(dict(held, AllowedCPUs="0-7"), lanes)                   # the helpers' processors not named
assert narrow == ["the engine's helper lane uses processors 1,8-13 and it names 0-7"], narrow
small = duck.allowance_short(dict(held, MemoryMax=str(8 * G)), lanes)                 # the engine's 16 GiB does not fit
assert small == ["the engine is set to 16 GiB and its memory ceiling is 8.0 GiB"], small
assert duck.allowance_short(bare, [("the engine", None, 16 * G)])[0] == "it names no processors"   # before Enter: no list yet
EOF
echo "DRY RUN PASSED"
