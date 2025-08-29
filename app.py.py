import fitz  # PyMuPDF
import json

def load_glossary(json_file):
    """Load glossary terms from a JSON file."""
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

def make_interactive(pdf_file, glossary_file, output_file):
    """Add glossary notes to a PDF and save a new interactive version."""
    glossary = load_glossary(glossary_file)

    doc = fitz.open(pdf_file)
    total_matches = 0

    for page_num in range(len(doc)):
        page = doc[page_num]

        for entry in glossary["entries"]:
            term = entry["term"]
            definition = entry["definition"]

            # Search for term (case-insensitive)
            matches = page.search_for(term, quads=False)

            for match in matches:
                total_matches += 1
                # Add a sticky-note annotation at the top-left of the found text
                page.add_text_annot(
                    match.tl,
                    f"{entry['term']}: {definition}"
                )

    if total_matches == 0:
        print("⚠️ No glossary terms were found in the document. Check spellings / case / PDF text.")
    else:
        print(f"✅ Added {total_matches} glossary annotations.")

    doc.save(output_file, deflate=True)
    print(f"💾 Saved: {output_file}")


if __name__ == "__main__":
    make_interactive("dune.pdf", "glossary(1).txt", "dune_interactive.pdf")
