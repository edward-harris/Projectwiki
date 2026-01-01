from . import util
import random 
from django.shortcuts import render, redirect

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    print(f"Requested title: {title}")
    content = util.get_entry(title)
    if content is None:
        print(f"Entry not found")
        return render(request, "encyclopedia/error.html", {
            "message": "Entry not found."
        })
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": util.convert_markdown(content)
    })

def create(request):
    if request.method == "POST":
        title = request.POST["title"]
        content = request.POST["content"]
        if util.get_entry(title):
            return render(request, "encyclopedia/error.html", {
                "message": "Entry already exists."
            })
        util.save_entry(title, content)
        return redirect("entry", title=title)
    return render(request, "encyclopedia/create.html")

def search(request):
    q = request.GET.get("q", "")
    entries = util.list_entries()

    # Case-insensitive match for exact title
    for entry in entries:
        if entry.lower() == q.lower():
            return redirect("entry", title=entry)

    # Partial matches
    results = [e for e in entries if q.lower() in e.lower()]

    return render(request, "encyclopedia/search.html", {
        "results": results,
        "query": q
    })

       

def edit(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Entry not found."
        })

    if request.method == "POST":
        updated = request.POST["content"]
        util.save_entry(title, updated)
        return redirect("entry", title=title)

    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content
    })

import random 
from django.shortcuts import render, redirect
from . import util

def random_page(request):
    entries = util.list_entries()
    choices = random.sample(entries, min(len(entries), 5))
    return render(request, "encyclopedia/random.html", {
        "choices": choices
    })      