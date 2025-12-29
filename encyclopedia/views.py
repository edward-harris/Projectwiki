from django.http import HttpResponse
from django.shortcuts import render
from . import util

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Sorry, this page does not exist."
        })
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": content
    })

def index(request):
    entries = util.list_entries()
    return render(request, "encyclopedia/index.html", {
        "entries": entries
    })

from django.shortcuts import render, redirect
from . import util

def edit(request, title):
    if request.method == "GET":
        content = util.get_entry(title)
        if content is None:
            return render(request, "encyclopedia/error.html", {
                "message": f"The entry '{title}' does not exist."
            })
        return render(request, "encyclopedia/edit.html", {
            "title": title,
            "content": content
        })

    elif request.method == "POST":
        new_content = request.POST.get("content")
        util.save_entry(title, new_content)
        return redirect("entry", title=title)
    

# Search view to handle queries
from django.views.decorators.http import require_GET

@require_GET
def search(request):
    query = request.GET.get("q", "")
    entries = util.list_entries()

    # Redirect to exact match (case-insensitive)
    for entry in entries:
        if entry.lower() == query.lower():
            return redirect("entry", title=entry)

    # Partial match results
    results = sorted(
        [entry for entry in entries if query.lower() in entry.lower()]
    )
    
    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": results
    })


""
""
""