# S1_MC_02 - Command router using match/case

def run_command(cmd):
    match cmd:
        case "start":
            return "STARTED"
        case "stop":
            return "STOPPED"
        case "status":
            return "RUNNING"
        case _:
            return "UNKNOWN_COMMAND"


# Tests
tests = ["start", "stop", "status", "restart", "", None]

for t in tests:
    print(f"cmd={t!r} -> result={run_command(t)}")
