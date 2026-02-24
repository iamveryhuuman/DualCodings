#!/usr/bin/env python3
import sys
import os
import datetime

CONTEXT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)))
SNAPSHOT_PATH = os.path.join(CONTEXT_DIR, "SNAPSHOT.md")

def read_file(path):
    if not os.path.exists(path):
        return "File not found."
    with open(path, "r") as f:
        return f.read()

def write_file(path, content):
    with open(path, "w") as f:
        f.write(content)

def get_status():
    print("\n--- CURRENT SNAPSHOT ---")
    print(read_file(SNAPSHOT_PATH))

def checkpoint(message):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    snapshot = read_file(SNAPSHOT_PATH)
    
    lines = snapshot.split("\n")
    new_lines = []
    found = False
    for line in lines:
        if line.startswith("- **Last Task:**"):
            new_lines.append(f"- **Last Task:** {message} ({now})")
            found = True
        else:
            new_lines.append(line)
    
    if not found:
        new_lines.append(f"- **Last Task:** {message} ({now})")
        
    write_file(SNAPSHOT_PATH, "\n".join(new_lines))
    print(f"✅ Checkpoint saved: {message}")

def handover():
    snapshot = read_file(SNAPSHOT_PATH)
    print("\n--- HANDOVER START ---")
    print("Copy the following into your next AI chat:\n")
    print("I am working on the 'DualCodings' project. Here is the current state:")
    print("\n" + snapshot)
    print("\nPlease read .context/README.md for the full protocol.")
    print("\n--- HANDOVER END ---")

def help():
    print("Usage: ctx [status | checkpoint <msg> | handover | help]")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        help()
        sys.exit(1)
    
    cmd = sys.argv[1]
    
    if cmd == "status":
        get_status()
    elif cmd == "checkpoint":
        if len(sys.argv) < 3:
            print("Error: Provide a checkpoint message.")
        else:
            checkpoint(" ".join(sys.argv[2:]))
    elif cmd == "handover":
        handover()
    else:
        help()
