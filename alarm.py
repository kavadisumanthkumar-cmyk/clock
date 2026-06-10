import argparse
import json
import os
import sys
import time
from datetime import datetime

ALARMS_FILE = os.path.expanduser("~/.alarms.json")


def load():
    if not os.path.exists(ALARMS_FILE):
        return []
    with open(ALARMS_FILE) as f:
        return json.load(f)


def save(alarms):
    with open(ALARMS_FILE, "w") as f:  # save it
        json.dump(alarms, f, indent=2)


def cmd_set(args):
    try:
        datetime.strptime(args.time, "%H:%M")
    except ValueError:
        print("bad time format, use HH:MM (24h)")
        sys.exit(1)

    alarms = load()
    new_id = max((a["id"] for a in alarms), default=0) + 1
    alarms.append({"id": new_id, "time": args.time, "label": args.label})
    save(alarms)
    print(f"alarm {new_id} set for {args.time} ({args.label})")


def cmd_list(args):
    alarms = load()
    if not alarms:
        print("no alarms")
        return
    for a in alarms:
        print(f"  [{a['id']}] {a['time']}  {a['label']}")


def cmd_delete(args):
    alarms = load()
    filtered = [a for a in alarms if a["id"] != args.id]
    if len(filtered) == len(alarms):
        print(f"no alarm with id {args.id}")
        sys.exit(1)
    save(filtered)
    print(f"deleted {args.id}")


def cmd_run(args):
    fired = set()
    print("running — ctrl+c to stop\n")
    try:
        while True:
            now = datetime.now()
            t = now.strftime("%H:%M")
            today = now.strftime("%Y-%m-%d")
            print(f"\r  {now.strftime('%H:%M:%S')}  ", end="", flush=True)

            for a in load():
                key = (a["id"], today)
                if a["time"] == t and key not in fired:
                    fired.add(key)
                    print(f"\n\n  *** [{a['id']}] {a['time']} — {a['label']} ***")
                    for _ in range(5):
                        sys.stdout.write("\a")
                        sys.stdout.flush()
                        time.sleep(0.4)
                    print()

            time.sleep(1)
    except KeyboardInterrupt:
        print("\nstopped.")


def main():
    p = argparse.ArgumentParser(description="terminal alarm clock")
    sub = p.add_subparsers(dest="cmd")
    sub.required = True

    s = sub.add_parser("set", help="add an alarm")
    s.add_argument("time", metavar="HH:MM")
    s.add_argument("label", nargs="?", default="alarm")
    s.set_defaults(func=cmd_set)

    l = sub.add_parser("list", help="show alarms")
    l.set_defaults(func=cmd_list)

    d = sub.add_parser("delete", help="remove alarm by id")
    d.add_argument("id", type=int)
    d.set_defaults(func=cmd_delete)

    r = sub.add_parser("run", help="start the alarm loop")
    r.set_defaults(func=cmd_run)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
