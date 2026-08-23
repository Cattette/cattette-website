from bs4 import BeautifulSoup
from pathlib import Path
from collections import defaultdict

SOURCE_FILE = Path("./engDRA_vpl.xml")
OUTPUT_DIR = Path("../../content/projects/bible/dr/")

def main():
    raw_data = BeautifulSoup(open(SOURCE_FILE), "xml")
    books = parse_verses(raw_data)
    for book in books:
        make_md(books[book])

def parse_verses(data: BeautifulSoup):
    # create a dict of all the books and their chapters, eg "EXO 2"
    chapter_list = defaultdict(dict)
    book_list = []
    for verse in data.find_all("v"):
        book = f"verse['b']"
        if book not in book_list:
            book_list.append(book)
        book_chapter = f"{verse['b']}-{verse['c'].zfill(2)}"
        # add book and chapter info to dict
        if book_chapter not in chapter_list:
            chapter_list[book_chapter].update(
                {
                    "book": f"{verse['b']}",
                    "book_nr": f"{len(book_list)}",
                    "chapter": f"{verse['c']}",
                    "text": [],
                }
            )
        # add verse number and verse text as small lists
        # inside the "text" key of the dictionary
        chapter_list[book_chapter]["text"].append([verse["v"], verse.string])
    return chapter_list


def make_md(chapter):
    lines = []
    title = f"{chapter['book']} {chapter['chapter']}"
    frontmatter = f"---\ndraft: false\ntitle: '{title}'\n---\n"
    lines.append(frontmatter)
    lines.append(f"# {title}")
    # add each verse
    for verse in chapter["text"]:
        lines.append(f"\n\n{verse[0]} {verse[1]}")
    dir = f"{OUTPUT_DIR}/{chapter["book"]}"
    Path(dir).mkdir(parents=True, exist_ok=True)
    with open(f"{dir}/{chapter["chapter"]}.md", "w") as f:
        f.writelines(lines)

main()
