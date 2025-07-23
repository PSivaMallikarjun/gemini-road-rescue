import os
import glob
import subprocess

def launch_agents(agent_dir):
    agents = sorted(glob.glob(os.path.join(agent_dir, "*.py")))
    for agent in agents:
        if os.path.basename(agent) != "__init__.py":  # Skip __init__.py if present
            print(f"Launching {agent}")
            subprocess.Popen(["python", agent])

if __name__ == "__main__":
    # Adjust this path if your working directory is different
    agent_directory = os.path.join("agents", "sub_agents")
    launch_agents(agent_directory)
