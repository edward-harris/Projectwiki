import re

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
import markdown2

def convert_markdown(content):
    return markdown2.markdown(content)


import os

def list_entries():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    entries_dir = os.path.join(base_dir, "entries")
    try:
        filenames = os.listdir(entries_dir)
        return sorted([
            os.path.splitext(filename)[0]
            for filename in filenames
            if filename.endswith(".md")
        ])
    except FileNotFoundError:
        return []


def save_entry(title, content):
    """
    Saves an encyclopedia entry, given its title and Markdown
    content. If an existing entry with the same title already exists,
    it is replaced.
    """
    filename = f"entries/{title}.md"
    if default_storage.exists(filename):
        default_storage.delete(filename)
    default_storage.save(filename, ContentFile(content))


import os

def get_entry(title):
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        entries_path = os.path.join(base_dir, "entries", f"{title}.md")
        with open(entries_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None
