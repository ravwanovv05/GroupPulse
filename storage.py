import json


messages_file = 'messages.json'

def load_messages():
    """Load all saved messages from the JSON file"""
    if messages_file == '':
        return []

    try:
        with open(messages_file, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []

def save_message(message_data):
    """Save a message unless that message already exists."""
    messages = load_messages()

    exists = any(
        item['group_id'] == message_data['group_id']
        and item['message_id'] == message_data['message_id']
        for item in messages
    )

    if exists:
        return

    messages.append(message_data)

    with open(messages_file, 'w', encoding='utf-8') as file:
        json.dump(
            messages,
            file,
            ensure_ascii=False,
            indent=4
        )
