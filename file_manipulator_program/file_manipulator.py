import sys

# ファイル操作用関数
def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("そのファイルは存在していません")
        sys.exit(1)

def write_file(filename, new_text):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(new_text)

# コマンド別操作用関数
def do_reverse(inputpath, outputpath):
    file_text = read_file(inputpath)
    new_text = file_text[::-1]
    write_file(outputpath, new_text)

def do_copy(inputpath, outputpath):
    file_text = read_file(inputpath)
    write_file(outputpath, file_text)

def do_duplicate_contents(inputpath, n):
    file_text = read_file(inputpath)
    try:
        new_text = file_text * int(n)
    except ValueError:
        print("読み込むファイルの後ろには繰り返す回数を渡してください")
        sys.exit(1)
    write_file(inputpath, new_text)

def do_replace_string(inputpath, needle, newstring):
    file_text = read_file(inputpath)
    new_text = file_text.replace(needle, newstring)
    write_file(inputpath, new_text)

def do_insert_dots(inputpath, outputpath):
    file_text = read_file(inputpath)
    new_text = ""
    for i in range(len(file_text)):
        if i == len(file_text) - 1:
            new_text += file_text[i]
        else:
            new_text += file_text[i] + "."
    write_file(outputpath, new_text)

def do_help():
    dict_commands = {
        "reverse": "中身を逆順にして書き出すコマンド",
        "copy": "ファイルを複製するコマンド",
        "duplicate-contents": "中身を n 回繰り返すコマンド",
        "replace-string": "文字列を一括置換するコマンド",
        "insert-dots": "一文字ずつの間にドットを挟むコマンド"
    }
    dict_args = {
        "inputpath": "読み込むファイル",
        "outputpath": "書き出すファイル",
        "n": "ファイルの中身を繰り返す回数",
        "needle": "置換前の文字列",
        "newstring": "置換後の文字列"
    }

    print("================================")
    print("コマンド一覧")
    print("================================")
    for cmd, dict in dict_commands.items():
        print(f"{cmd}: {dict}")

    print("================================")
    print("引数一覧")
    print("================================")
    for arg, dict in dict_args.items():
        print(f"{arg}: {dict}")

def main():
    try:
        command = sys.argv[1]
    except IndexError:
        print("サブコマンドを入力してください")
        sys.exit(1)

    if command == "help":
        do_help()
        return

    try:
        input_file = sys.argv[2]
    except IndexError:
        print("サブコマンドの後ろに読み込むファイルを渡してください")
        sys.exit(1)

    if command == "reverse":
        try:
            do_reverse(input_file, sys.argv[3])
        except IndexError:
            print("読み込むファイルの後ろに書き出し用のファイルを渡してください")
            sys.exit(1)

    elif command == "copy":
        try:
            do_copy(input_file, sys.argv[3])
        except IndexError:
            print("読み込むファイルの後ろに書き出し用のファイルを渡してください")
            sys.exit(1)

    elif command == "duplicate-contents":
        try:
            do_duplicate_contents(input_file, sys.argv[3])
        except IndexError:
            print("読み込むファイルの後ろに繰り返す回数を渡してください")
            sys.exit(1)

    elif command == "replace-string":
        try:
            needle = sys.argv[3]
        except IndexError:
            print("読み込むファイルの後ろに置換前の文字列を渡してください")
            sys.exit(1)

        try: 
            newstring = sys.argv[4]
        except IndexError:
            print("置換前の文字列の後ろに置換後の文字列を渡してください")
            sys.exit(1)
        
        do_replace_string(input_file, needle, newstring)

    elif command == "insert-dots":
        try:
            do_insert_dots(input_file, sys.argv[3])
        except IndexError:
            print("読み込むファイルの後ろに書き出し用のファイルを渡してください")
            sys.exit(1)

    else:
        print("そのコマンドは対応していません")
        sys.exit(1)

if __name__ == "__main__":
    main()