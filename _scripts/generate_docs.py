#!/usr/bin/env python3
"""
generate_docs.py — genererar docs/<sektion>/ från rotmapparnas källfiler.

Kör lokalt:  python3 _scripts/generate_docs.py
Körs också automatiskt av GitHub Actions innan Astro bygger.

Lägg till nya böcker i BOOK_MAP nedan — det är den enda raden du behöver ändra.
"""

import os
import re
import shutil

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR  = os.path.join(REPO_ROOT, "docs")
LINKEDIN  = "https://www.linkedin.com/in/marcusmedina/"

USBORNE_URL = "https://usborne.com/row/books/computer-and-coding-books"

# Mappa: rotmapp → (docs-sektion, boktitel, nav_order, beskrivning, PDF på Usbornes Drive)
# Usbornes villkor: vi får länka till PDF:erna men inte lägga upp dem, och varje
# anpassning ska nämna boken och länka till USBORNE_URL. Det sköts nedan.
BOOK_MAP = {
    "computer_battlegames": (
        "battlegames", "Computer Battlegames", 10,
        "battle games for the ZX-81, BBC Micro and Commodore 64, modernised in C#.",
        "https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?resourcekey=0-v2liG0G60g8b7DXjJtDBXg",
    ),
    "computer_spacegames": (
        "spacegames", "Computer Spacegames", 20,
        "space games for the ZX-81, BBC Micro and Commodore 64, modernised in C#.",
        "https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA",
    ),
    "computer_spygames": (
        "spygames", "Computer Spy Games", 30,
        "spy games for the ZX-81, BBC Micro and Commodore 64, modernised in C#.",
        "https://drive.google.com/file/d/0Bxv0SsvibDMTdGY0VEQzSGZnelU/view?resourcekey=0-twRy7ZBMfpwWVPpIrYm3rA",
    ),
    "creepy_computer_games": (
        "creepy", "Creepy Computer Games", 40,
        "creepy games for the ZX-81, BBC Micro and Commodore 64, modernised in C#.",
        "https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg",
    ),
    "weird_computer_games": (
        "weird", "Weird Computer Games", 50,
        "weird games for the ZX-81, BBC Micro and Commodore 64, modernised in C#.",
        "https://drive.google.com/file/d/0Bxv0SsvibDMTb2VxczM3WGNBLUE/view?resourcekey=0-j1yS0V3ZGPVB-DbKtMQw8Q",
    ),
}

COVER = "img/cover.jpg"  # enda bilden ur boken vi visar: omslaget, max 400 px brett

SKIP_FILES = {"readme.md", "README.md"}


DESC_MAX_LEN = 155
DESC_MIN_LEN = 40


def extract_title(content: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)", content, re.MULTILINE)
    return m.group(1).strip() if m else fallback


def yaml_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def strip_markdown(text: str) -> str:
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'\1', text)
    text = re.sub(r'_([^_]+)_', r'\1', text)
    return re.sub(r'\s+', ' ', text).strip()


def is_skippable_block(para: str) -> bool:
    lines = [l.strip() for l in para.split('\n') if l.strip()]
    if not lines:
        return True
    bold_labels = sum(1 for l in lines if re.match(r'^\*\*[^*]+\*\*\s*:', l))
    list_lines = sum(1 for l in lines if re.match(r'^([-*+]|\d+[.)])\s+', l))
    return bold_labels >= max(1, len(lines) - 1) or list_lines >= max(1, len(lines) - 1)


def extract_description(body: str) -> str | None:
    """Hämtar en verklig beskrivning ur spelets story-text istället för mall-text."""
    clean_body = re.sub(r'<details\b[^>]*>.*?</details>', '', body, flags=re.DOTALL | re.IGNORECASE)
    clean_body = re.sub(r'```.*?```', '', clean_body, flags=re.DOTALL)
    m = re.search(r'^#\s+.+$', clean_body, re.MULTILINE)
    if m:
        clean_body = clean_body[m.end():]

    collected = ""
    for para in re.split(r'\n\s*\n', clean_body):
        para = para.strip()
        if not para or para.startswith('#') or para.startswith('|'):
            continue
        if re.fullmatch(r'[-*_]{3,}', para):  # horisontell linje
            continue
        if is_skippable_block(para):
            continue
        clean = strip_markdown(para)
        if not clean:
            continue
        collected = f"{collected} {clean}".strip() if collected else clean
        if len(collected) >= DESC_MIN_LEN:
            break

    if collected.rstrip().endswith(':'):
        sentences = re.split(r'(?<=[.!?])\s+', collected.rstrip())
        collected = ' '.join(sentences[:-1]) if len(sentences) > 1 else ""

    if len(collected) < DESC_MIN_LEN:
        return None
    if len(collected) > DESC_MAX_LEN:
        cut = collected[:DESC_MAX_LEN].rsplit(' ', 1)[0]
        collected = cut.rstrip('.,;:—-') + "…"
    return collected


def write_index(dest_dir: str, title: str, nav_order: int, description: str,
                pdf_url: str, game_count: int, has_cover: bool) -> None:
    os.makedirs(dest_dir, exist_ok=True)
    meta_desc = f"{game_count} {description[0].upper()}{description[1:]}".rstrip(".")
    cover = f"![Cover of {title}](./{COVER})\n\n" if has_cover else ""
    content = (
        f"---\n"
        f"title: {title}\n"
        f'description: "{yaml_escape(meta_desc)}"\n'
        f"nav_order: {nav_order}\n"
        f"has_children: true\n"
        f"---\n\n"
        f"# {title}\n\n"
        f"{cover}"
        f"{game_count} {description}\n\n"
        f"- **The original book:** [{title} (PDF)]({pdf_url}), free to download from Usborne\n"
        f"- **All of Usborne's computer books:** [usborne.com]({USBORNE_URL})\n\n"
        f"Original book by Usborne Publishing. "
        f"Code conversion by [Marcus Ackre Medina]({LINKEDIN}).\n"
    )
    with open(os.path.join(dest_dir, "index.md"), "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  ✓ index.md")


def credit_footer(book_title: str, pdf_url: str) -> str:
    """Krediteringen Usbornes villkor kräver: bokens namn och länk till deras sida."""
    return (
        f"\n\n---\n\n"
        f"Adapted from *{book_title}* by Usborne Publishing. "
        f"Read the original in [the book (PDF)]({pdf_url}), "
        f"or see [all of Usborne's computer books]({USBORNE_URL}).\n"
    )


def write_game_page(src_path: str, dest_dir: str, parent_title: str,
                    nav_order: int, pdf_url: str) -> None:
    with open(src_path, encoding="utf-8") as f:
        body = f.read()

    fname = os.path.basename(src_path)
    title = extract_title(body, fname.replace("_", " ").replace(".md", "").title())
    description = extract_description(body) or f"{title} — {parent_title}, Usborne Revival"

    # Fixa HTML-block så markdown (kodblock) inuti <details> renderas
    body = re.sub(r"<details(?!\s[^>]*markdown)", r'<details markdown="1"', body)

    front = (
        f"---\n"
        f'title: "{title}"\n'
        f'description: "{yaml_escape(description)}"\n'
        f"parent: {parent_title}\n"
        f"nav_order: {nav_order}\n"
        f"---\n"
    )

    page = front + "\n" + body.rstrip() + credit_footer(parent_title, pdf_url)

    with open(os.path.join(dest_dir, fname), "w", encoding="utf-8") as f:
        f.write(page)
    print(f"  ✓ {fname}")


def main() -> None:
    for src_folder, (dest_section, title, nav_order, description, pdf_url) in BOOK_MAP.items():
        src_dir  = os.path.join(REPO_ROOT, src_folder)
        dest_dir = os.path.join(DOCS_DIR, dest_section)

        if not os.path.isdir(src_dir):
            print(f"⚠  {src_folder}/ saknas — hoppar över")
            continue

        game_files = sorted(
            f for f in os.listdir(src_dir)
            if f.endswith(".md") and f not in SKIP_FILES
        )

        os.makedirs(dest_dir, exist_ok=True)
        print(f"\n{src_folder}/ → docs/{dest_section}/")

        write_index(dest_dir, title, nav_order, description, pdf_url,
                    len(game_files), os.path.isfile(os.path.join(src_dir, COVER)))

        for i, fname in enumerate(game_files, start=1):
            write_game_page(
                src_path     = os.path.join(src_dir, fname),
                dest_dir     = dest_dir,
                parent_title = title,
                nav_order    = i,
                pdf_url      = pdf_url,
            )

        # Kopiera img/ (bara omslaget, se COVER)
        for entry in sorted(os.listdir(src_dir)):
            src_sub = os.path.join(src_dir, entry)
            if not os.path.isdir(src_sub):
                continue
            dest_sub = os.path.join(dest_dir, entry)
            if os.path.exists(dest_sub):
                shutil.rmtree(dest_sub)
            shutil.copytree(src_sub, dest_sub)
            print(f"  ✓ {entry}/ ({len(os.listdir(dest_sub))} filer)")

    print("\nKlart.")


if __name__ == "__main__":
    main()
