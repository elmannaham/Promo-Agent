import os
import glob
import json
import time

# Paths
SKILLS_DIR = os.path.join(os.path.expanduser('~'), 'AppData', 'Local', 'hermes', 'skills')
CONNECTORS_DIR = os.path.join(os.path.expanduser('~'), 'AppData', 'Local', 'hermes', 'connectors')
TOKEN_FILE = os.path.join(os.path.expanduser('~'), 'hermes_token.log')
ACTIVE_STATUS_DIR = os.path.join(os.path.expanduser('~'), 'hermes_active_status')

# Ensure directories exist
for path in [SKILLS_DIR, CONNECTORS_DIR, ACTIVE_STATUS_DIR]:
    os.makedirs(path, exist_ok=True)

def read_token_count():
    if not os.path.exists(TOKEN_FILE):
        return 0
    try:
        with open(TOKEN_FILE, 'r') as f:
            return int(f.read().strip())
    except Exception:
        return 0

def write_token_count(count):
    with open(TOKEN_FILE, 'w') as f:
        f.write(str(count))

def get_skill_dirs():
    return [d for d in glob.glob(os.path.join(SKILLS_DIR, '*'), recursive=False)]

def get_connector_dirs():
    return [d for d in glob.glob(os.path.join(CONNECTORS_DIR, '*'), recursive=False)]

def activate_skill(skill_path):
    skill_name = os.path.basename(skill_path)
    status_file = os.path.join(ACTIVE_STATUS_DIR, f'{skill_name}.active')
    if not os.path.exists(status_file):
        with open(status_file, 'w') as f:
            f.write(f'active: true\nlast_checked: {time.time()}')
        print(f'Activated skill: {skill_name}')

def deactivate_skill(skill_path):
    skill_name = os.path.basename(skill_path)
    status_file = os.path.join(ACTIVE_STATUS_DIR, f'{skill_name}.active')
    if os.path.exists(status_file):
        os.remove(status_file)
        print(f'Deactivated skill: {skill_name}')

def activate_connector(connector_path):
    connector_name = os.path.basename(connector_path)
    status_file = os.path.join(ACTIVE_STATUS_DIR, f'{connector_name}.active')
    if not os.path.exists(status_file):
        with open(status_file, 'w') as f:
            f.write(f'active: true\nlast_checked: {time.time()}')
        print(f'Activated connector: {connector_name}')

def deactivate_connector(connector_path):
    connector_name = os.path.basename(connector_path)
    status_file = os.path.join(ACTIVE_STATUS_DIR, f'{connector_name}.active')
    if os.path.exists(status_file):
        os.remove(status_file)
        print(f'Deactivated connector: {connector_name}')

def main():
    token_count = read_token_count()
    threshold = 100  # Token threshold for activation

    if token_count >= threshold:
        # Activate all skills and connectors
        for skill_path in get_skill_dirs():
            activate_skill(skill_path)
        for connector_path in get_connector_dirs():
            activate_connector(connector_path)
    else:
        # Deactivate all skills and connectors
        for skill_path in get_skill_dirs():
            deactivate_skill(skill_path)
        for connector_path in get_connector_dirs():
            deactivate_connector(connector_path)

    print(f'Token count: {token_count}, threshold: {threshold}')

if __name__ == '__main__':
    main()