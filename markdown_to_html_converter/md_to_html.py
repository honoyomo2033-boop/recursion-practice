import sys
import markdown

def main():
    if len(sys.argv) < 3:
        print("Usage: python3 md_to_html.py <input.md> <output.html>")
        sys.exit(1)

    inputpath = sys.argv[1]
    outputpath = sys.argv[2]

    try:
        with open(inputpath, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"エラー: ファイル '{inputpath}' が見つかりませんでした")
        sys.exit(1)

    html_text = markdown.markdown(text, extensions=["tables", "fenced_code"])

    with open(outputpath, "w", encoding="utf-8") as f:
        f.write(html_text)

if __name__ == "__main__":
    main()