"""
demo_runner.py  -  Backup/offline demo of the capstone agent flow.

Shows:  goal -> reasoning steps -> approval -> result
No API key and no internet needed, so the demo never fails on stage.
Replace the fake functions with calls to your real capstone code if you want.

Run:   python demo_runner.py            (asks you to approve)
       python demo_runner.py --auto     (auto-approves, good for recording)
       python demo_runner.py --reject   (shows the rejected path)
"""
import sys
import time

# ---- Risk levels (same idea as Week 8 Day 3) ----
RISK = {
    "search_docs": "READ",
    "get_customer": "READ",
    "draft_email": "SEND_DELETE",   # needs human approval
    "update_crm": "WRITE",          # needs human approval
}
NEEDS_APPROVAL = {"WRITE", "SEND_DELETE"}


def pause(seconds=0.6):
    time.sleep(seconds)


def run_tool(name, args):
    """Fake tools. Replace with your real ones."""
    if name == "search_docs":
        return "Refund policy: refunds allowed within 30 days."
    if name == "get_customer":
        return {"name": "Asha", "plan": "Pro", "order": "A-1042"}
    if name == "draft_email":
        return "Email drafted to Asha about refund."
    if name == "update_crm":
        return "CRM note saved for order A-1042."
    return "unknown tool"


def ask_approval(tool, args, mode):
    print(f"\n  [APPROVAL NEEDED] Tool: {tool}  Args: {args}")
    if mode == "--auto":
        print("  Reviewer: approve (auto)")
        return True
    if mode == "--reject":
        print("  Reviewer: reject (demo)")
        return False
    answer = input("  Approve? (y/n): ").strip().lower()
    return answer == "y"


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    goal = "Customer Asha wants a refund for order A-1042. Handle it."
    print("GOAL:", goal)
    pause()

    # The "reasoning steps" a real agent would produce (hard-coded for demo)
    plan = [
        ("I need the refund policy first.", "search_docs", {"query": "refund policy"}),
        ("Now I need the customer details.", "get_customer", {"id": "A-1042"}),
        ("Policy allows it. I will draft an email.", "draft_email", {"to": "asha@example.com"}),
        ("I will record this in the CRM.", "update_crm", {"order": "A-1042"}),
    ]

    audit_log = []  # like the agent_steps table
    stopped = False
    for i, (thought, tool, args) in enumerate(plan, start=1):
        print(f"\nSTEP {i}: {thought}")
        pause()
        risk = RISK[tool]
        print(f"  Tool: {tool}   Risk: {risk}")

        if risk in NEEDS_APPROVAL:
            approved = ask_approval(tool, args, mode)
            if not approved:
                print("  -> Rejected. Agent stops this action safely.")
                audit_log.append((i, tool, risk, "rejected"))
                stopped = True
                break
            decision = "approved"
        else:
            decision = "auto-allowed"

        result = run_tool(tool, args)
        print("  Result:", result)
        audit_log.append((i, tool, risk, decision))

    print("\n--- AUDIT TRAIL ---")
    for step, tool, risk, decision in audit_log:
        print(f"  step {step}: {tool:<13} {risk:<12} {decision}")
    print("\nFINAL:", "Run stopped by reviewer." if stopped else "Refund handled successfully.")


if __name__ == "__main__":
    main()
