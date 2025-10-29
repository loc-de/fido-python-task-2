from utils.db import client
from config import Config
from uuid import UUID


def create_note(text: str) -> UUID:
    coll = client.collections.get(Config.CLASS_NAME)
    note_id = coll.data.insert({'text': text})

    return note_id


def get_note(note_id: UUID) -> str | None:
    coll = client.collections.get(Config.CLASS_NAME)
    item = coll.query.fetch_object_by_id(note_id)

    return None if not item else item.properties['text']


def search_notes(query: str, limit: int = 5) -> list[dict[str, str]]:
    coll = client.collections.get(Config.CLASS_NAME)
    response = coll.query.near_text(query=query, limit=limit)

    return [
        {'id': o.uuid, 'text': o.properties['text']}
        for o in response.objects
    ]
