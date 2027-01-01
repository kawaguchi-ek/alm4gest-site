#!/usr/bin/env python3
"""組んだサイトの全部の HTML に、計測の台本がちょうど1つあるかを見る（ALM-345）。

  python3 _tools/pv/check_pages.py <jekyll が組んだフォルダ>

終了コード 0=全部にある／1=無い・2つあるページがある／2=引数が違う・HTML が無い
"""
import pathlib
import sys

MARK = "'/v1/pv'"


def skipped(path: pathlib.Path) -> set[str]:
    lines = [x.strip() for x in path.read_text(encoding="utf-8").splitlines()]
    return {x.split(None, 1)[0] for x in lines if x and not x.startswith("#")}


def wrong(root: pathlib.Path, skip: set[str]) -> tuple[int, list[str]]:
    pages = sorted(root.rglob("*.html"))
    out = []
    for page in pages:
        name = page.relative_to(root).as_posix()
        n = page.read_text(encoding="utf-8").count(MARK)
        want = 0 if name in skip else 1
        if n != want:
            out.append(f"{name}: 計測の台本が{n}個（{want}個のはず）")
    return len(pages), out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    total, bad = wrong(pathlib.Path(sys.argv[1]), skipped(pathlib.Path(__file__).with_name("skip.txt")))
    if not total:
        print("HTML がありません")
        return 2
    for line in bad:
        print("NG", line)
    print(f"計測の台本: {total}ページ中 NG {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
