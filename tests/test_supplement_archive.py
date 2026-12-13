"""Unit tests for the build of the supplementary data archive: the masking function, the
schema of a trial record and the small readers. No results/ data is read; the host, the
user and the identifiers below are made up."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.release import build_supplement_archive as B  # noqa: E402

B.register_identifiers({m[0]: ("route-a/maker/" if m[6] == 2 else "route-b/vendor/") + m[4]
                        for m in B.MODELS})
HOST = "llm.example.test"
URL = f"https://{HOST}/v1"
SERVER_ID = "route-a/maker/qwen3.5-35b-a3b"
MASK = B.make_masker(citation_ids=["1234.56789"], urls=[URL], hosts=[HOST],
                     model_ids=[SERVER_ID, "route-b/vendor/gpt-6.2-sol", "gpt-6.2-sol"],
                     users=["jdoe"], extra_paths=["/Users/jdoe/work/repo"])


def record(**over):
    rec = {"benchmark": "five_task", "model": "GPT 6.2 Sol", "arm": "tools", "task": "solve",
           "domain": "barman", "kind": "classical", "problem": "p01", "plan": None,
           "expected": None, "prompt_version": 1, "right": True, "outcome": "answer",
           "stop": "stop", "answer": "(grasp left shot1)", "answer_over_cap": False,
           "tool_calls": [{"tool": "classic_planner", "error": False}], "rounds": 2,
           "tokens": {"input": 10, "thinking": 0, "answer": 5}, "date": "2026-12-02"}
    rec.update(over)
    return rec


def halts(fn, *args):
    try:
        fn(*args)
    except B.Halt:
        return True
    return False


def test_the_citation_is_masked_in_every_spelling():
    assert MASK("alone (arXiv:1234.56789). Use") == "alone ([citation]). Use"
    assert MASK("see arxiv: 1234.56789v2 and 1234.56789") == "see [citation] and [citation]"


def test_the_api_server_is_masked_and_the_public_identifier_is_kept():
    assert MASK(f"POST {URL}/chat/completions failed") == "POST [API server] failed"
    assert MASK(f"host {HOST.upper()} refused") == "host [API server] refused"
    assert MASK(f"model {SERVER_ID} said") == "model maker/qwen3.5-35b-a3b said"
    assert MASK("route-b/vendor/gpt-6.2-sol") == "gpt-6.2-sol"
    assert MASK("gpt-6.2-sol") == "gpt-6.2-sol"
    assert B.public_id(SERVER_ID) == "maker/qwen3.5-35b-a3b"
    assert B.public_id("route-x/some-other-model") is None


def test_local_paths_and_the_suite_name_are_masked():
    assert MASK("saved to `/Users/jdoe/plans/plan_1.solution`.") == "saved to `[local path]`."
    assert MASK("at /home/jdoe/x/y.pddl line 3") == "at [local path] line 3"
    assert MASK("/Users/jdoe/work/repo/domains/a.pddl") == "[local path]"
    assert MASK("the PDDL-Copilot tools and pddl_copilot") == "the [tool suite] tools and [tool suite]"
    assert MASK("via pyvalidator. The `PyVAL` parser (pddl-pyvalidator 0.1.5)") == \
        "via [validation library]. The `[validation library]` parser ([validation library] 0.1.5)"
    # another user's path, and prose, are left as they are
    assert MASK("/home/user/domain.pddl is a hub") == "/home/user/domain.pddl is a hub"
    assert MASK("") == "" and MASK(None) is None


def test_masking_reaches_every_string_of_a_record():
    rec = record(answer=f"plan at /Users/jdoe/p.solution, see arXiv:1234.56789 ({HOST})",
                 tool_calls=[{"tool": "/Users/jdoe/x", "error": True}])
    out = B.mask_all(rec, MASK)
    assert out["answer"] == "plan at [local path], see [citation] ([API server])"
    assert out["tool_calls"] == [{"tool": "[local path]", "error": True}]
    assert out["tokens"] == rec["tokens"] and out["right"] is True


def test_the_record_schema():
    B.check_record(record())
    B.check_record(record(arm="no tools", tool_calls=[], rounds=1))
    assert halts(B.check_record, record(right=1))
    assert halts(B.check_record, record(arm="no tools"))            # a call without tools
    assert halts(B.check_record, record(outcome="no_answer_gateway"))
    assert halts(B.check_record, record(answer_over_cap=True))      # right and over the cap
    assert halts(B.check_record, record(answer="  "))               # right without an answer
    assert halts(B.check_record, record(date="2026-12-02T03:53:46Z"))
    assert halts(B.check_record, record(tool_calls=[{"tool": "x", "error": False,
                                                     "arguments": {}}]))
    extra = record()
    extra["request_id"] = "abc"
    assert halts(B.check_record, extra)
    ipc = {"benchmark": "ipc2026", "model": "GPT 6.2 Sol", "arm": "tools, plain message",
           "task": "solve", "set": "coins", "instance": "coins/p01", "file": "p01.pddl",
           "planner_alone_solved": True, "prompt_version": 1, "right": False,
           "planner_plan_valid": True, "outcome": "loop_exhausted", "stop": "tool_calls",
           "answer": "", "answer_over_cap": None, "tool_calls": [], "rounds": 10,
           "tokens": {"input": 1, "thinking": 0, "answer": 1}, "date": "2026-12-08"}
    B.check_record(ipc)
    assert halts(B.check_record, dict(ipc, planner_plan_valid=None))
    pb = {"benchmark": "planbench", "model": "Qwen3.5-35B", "arm": "no tools", "task": "solve",
          "domain": "Blocksworld", "config": "blocksworld_3", "instance_id": 7, "right": False,
          "outcome": "answer", "stop": "stop", "answer": "[PLAN]\n[PLAN END]",
          "answer_over_cap": False, "tool_calls": [], "rounds": 1,
          "tokens": {"input": 1, "thinking": 0, "answer": 1}, "date": "2026-12-05"}
    B.check_record(pb)


def test_tool_errors_and_the_call_list():
    assert B.tool_error('{"error": true, "message": "PDDL parse error"}')
    assert B.tool_error("Tool error: Tool 'x' not found")
    assert B.tool_error("Error executing tool save_plan: [Errno 30]")
    assert not B.tool_error('{"plan": ["(a)"], "solve_time": 0.1}')
    assert not B.tool_error("not json") and not B.tool_error('["a"]')
    row = [{"name": "numeric_planner", "arguments": {"domain": "(define"},
            "result": '{"error": true}'},
           {"name": "validate_plan", "arguments": {}, "result": '{"valid": true}'}]
    meta = [{"turn": 1, "call_id": "c1", "name": "numeric_planner", "is_error": False},
            {"turn": 2, "call_id": "c2", "name": "validate_plan", "is_error": False}]
    assert B.calls_of(row, meta) == [{"tool": "numeric_planner", "error": True},
                                     {"tool": "validate_plan", "error": False}]
    assert B.calls_of([], [dict(meta[0], is_error=True)]) == [{"tool": "numeric_planner",
                                                              "error": True}]
    assert B.calls_of(None, None) == []
    assert halts(B.calls_of, row, meta[:1])


def test_tokens_count_the_requests_that_were_sent():
    turns = [{"requested_at_utc": "2026-12-04T13:00:27Z", "reasoning_tokens": 3,
              "usage": {"prompt_tokens": 100, "completion_tokens": 10}},
             {"requested_at_utc": "2026-12-03T23:59:59Z", "reasoning_tokens": 0,
              "usage": {"input_tokens": 200, "output_tokens": 20}},
             {"kind": "no_room", "usage": None, "measured_prompt_tokens": 9999}]
    assert B.sent_tokens(turns) == {"requests": 2, "input": 300, "thinking": 3, "answer": 27,
                                    "first": "2026-12-03T23:59:59Z"}
    assert halts(B.sent_tokens, [{"reasoning_tokens": 5, "usage": {"output_tokens": 1}}])


def test_the_labels_of_the_checking_tasks():
    assert B.expected_of("validate_domain", "domain_neg", "") == "invalid"
    assert B.expected_of("validate_domain", "p03", "") == "valid"
    assert B.expected_of("validate_problem", "n02", "") == "invalid"
    assert B.expected_of("validate_plan", "p01", "b4") == "invalid"
    assert B.expected_of("validate_plan", "p01", "v1") == "valid"
    assert B.expected_of("solve", "p01", "") is None


def test_the_paper_tables_are_read():
    row = " & ".join(["$10.0$", "$\\mathbf{+20.5}$", "$+10.5$$^{\\dagger}$"] * 5)
    tex = ("\\begin{table*}\n\\begin{tabular}{@{}l@{}}\n"
           + "\n".join(f"{m[0].replace(' 6.2', '~6.2')} & {row} \\\\" for m in B.MODELS)
           + "\n\\end{tabular}\n\\begin{tabular}{l}\nGPT~6.2 Sol & $1.0$ \\\\\n\\end{tabular}\n"
           "\\label{tab:rates}\n\\end{table*}\n")
    got = B.table_rates(tex)
    assert len(got) == 50 and got[("GPT 6.2 Sol", "simulate")] == ("10.0", "+20.5")
    names = ("GPT", "Sonnet", "Haiku", "Qwen3.5-397B", "Qwen3.5-122B", "Qwen3.5-35B")
    line = (" & $238$ & $238$ & $242$ & $0.00$ {\\scriptsize$[-3.37,\\,+3.37]$} & $1$ & "
            "$+1.54$ & $0.961$ & $4$ & $95$ & $0$ & $1$ \\\\")
    tex2 = ("\\begin{table*}\n\\begin{tabular}{l}\n" + "\n".join(n + line for n in names)
            + "\n\\end{tabular}\n\\label{tab:ipc26}\n\\end{table*}\n")
    t2 = B.table_ipc26(tex2)
    assert t2["Claude Haiku 5.5"] == {
        "delivered": {"no-tools": 238, "tools-plain": 238, "tools": 242},
        "planner": {"tools-plain": 4, "tools": 95}, "lost": {"tools-plain": 0, "tools": 1}}


def test_the_scan_finds_what_the_masking_must_remove(tmp_path=None):
    import gzip
    import tempfile
    root = Path(tmp_path or tempfile.mkdtemp())
    (root / "trials").mkdir()
    sec = B.Secrets()
    sec.feed({"base_url": URL, "gateway_host": HOST, "turns": [{"request_host": HOST}],
              "gateway_model": SERVER_ID})
    assert sec.hosts == {HOST} and sec.urls == {URL} and sec.model_ids == {SERVER_ID}
    assert sec.host_domains() == {"example.test"}
    with gzip.open(root / "trials" / "a.jsonl.gz", "wt") as fh:
        fh.write('{"answer": "saved to /Users/jdoe/p; a hub; mail x@y.org and ok@kept.org"}\n')
    (root / "README.md").write_text(f"see {HOST} at 2026-12-02T03:53")
    pats = B.scan_patterns(sec, {"jdoe"}, {"1234.56789"}, {"Smith"},
                           {"names": set(), "emails": set(), "tokens": set()}, {"ok@kept.org"})
    report, emails = B.scan(root, pats)
    hit = {r["name"]: (r["hits"], r["strict_hits"]) for r in report if r["hits"]}
    assert hit["/Users/"] == (1, 1) and hit["user name of the machine's owner #1"] == (1, 1)
    assert hit["hub"] == (1, 0)
    assert hit["time of day (ISO timestamp)"] == (1, 1)
    assert hit["e-mail address not in the benchmark files"] == (1, 1)
    assert emails == {"x@y.org", "ok@kept.org"}
    assert any(n.startswith("API server host or URL") for n in hit)


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    for name, fn in tests:
        fn()
        print(f"ok  {name}")
    print(f"{len(tests)} tests passed")
