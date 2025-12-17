"""スタイル付きのゲームスコアボード用スプレッドシート artifact を生成する。

このスクリプトは、高レベル API を使って、``sample_jsons/GamesSimpleStyling.json`` に似た
複数シートの `SpreadsheetArtifact` を組み立てる方法を示します。
実行するとブックの JSON を標準出力に出力するか、``--output`` を指定してディスクに書き出します。
"""

from __future__ import annotations

import argparse
from pathlib import Path
from pprint import pprint

from oaiproto.coworker.pptx.utils_pb2 import Color, Fill, TextStyle
from oaiproto.coworker.xlsx.spreadsheet_pb2 import CfRule, DifferentialFormat

from artifact_tool import FileOutputType, SpreadsheetArtifact
from artifact_tool.spreadsheet.conditional_formatting import CfType, len_greater_than_zero_formula

HEADER_FILL_HEX = "FFB7E1CD"
HIGHLIGHT_FILL_HEX = "FFFFF2CC"

"""
このスクリプトは 2 シート（Game X / Game Y）を持つシンプルなスプレッドシートを作成し、
ヘッダー行に簡単なスタイルを適用して、プレイヤーのデータを入力します。

スタイルの作成とセルへの適用、条件付き書式、セル結合などを例示します。

実行例:
`python examples/spreadsheets/create_spreadsheet_with_styling.py --output ~/tmp/styled_xlsx.xlsx --format xlsx --render`
"""


def solid_fill(color_hex: str) -> Fill:
    """指定した RGB 16進カラーに対する、単色塗りの proto を返す。"""

    normalized = color_hex.lstrip("#").upper()
    return Fill(type="FILL_TYPE_SOLID", color=Color(type="COLOR_TYPE_RGB", value=normalized))


def create_styles(artifact: SpreadsheetArtifact) -> dict[str, int]:
    """再利用できるスタイルをブックに登録し、そのインデックスを返す。"""

    # ヘッダー用スタイル：太字、パステル塗り、中央揃え
    text_style = TextStyle(name="Aptos Narrow", family=2, scheme="minor", font_size=11, bold=True)
    header_cell_style_index = artifact.create_cell_format(
        text_style=text_style,
        fill=solid_fill(HEADER_FILL_HEX),
        horizontal_alignment="center",
        vertical_alignment="center",
    )

    # 勝者の強調表示などで再利用するハイライト用スタイル
    highlight_cell_style_index = artifact.create_cell_format(
        fill=solid_fill(HIGHLIGHT_FILL_HEX),
        text_style=text_style,
        horizontal_alignment="center",
        vertical_alignment="center",
    )

    return {
        "header": header_cell_style_index,
        "highlight": highlight_cell_style_index,
    }


def populate_first_game_sheet(artifact: SpreadsheetArtifact, style_indices: dict[str, int]) -> None:
    """スコアとサマリ行を含む "GameX" シートを作成する。"""

    sheet = artifact.sheet("GameX")
    sheet.set_sheet_styles(default_row_height=15.75)
    sheet.set_row_height(2, 35.25)

    sheet.set_column_widths("C", 13.1640625)
    sheet.set_column_widths("D", 13.5)
    sheet.set_column_widths("E", 11.1640625)
    sheet.set_column_widths("F", 40)

    headers_range = sheet.range("A2:G2")
    headers_range.set_values(
        [["", "名前", "ゲーム1 スコア", "ゲーム2 スコア", "合計スコア", "メモ", ""]]
    )
    headers_range.set_style_index(style_indices["header"])

    name_score_range = sheet.range("B3:D5")
    name_score_range.set_values(
        [
            ["Vicky", 12, 30],
            ["Yash", 20, 10],
            ["Bobby", 1000, 1030],
        ]
    )

    # Set the total score formula column
    # 合計スコア（数式）列を設定
    total_score_range = sheet.range("E3:E5")
    total_score_range.set_formulas([["=SUM(C3:D3)"], ["=SUM(C4:D4)"], ["=SUM(C5:D5)"]])

    notes_column = sheet.range("F3:F5")
    notes_column.set_values(
        [
            ["ミニゲームを制圧。"],
            ["Emily メインで守備が堅い。"],
            ["数字が不自然に高い。"],
        ]
    )

    # F5 を上書き
    sheet.cell("F5").value = "金曜日に再戦予定。"

    # 7 行目にサマリ行を入れる

    sheet.cell("B7").value = "勝者"
    sheet.cell("C7").formula = "=INDEX(B4:B6, MATCH(MAX(E4:E6), E4:E6, 0))"
    sheet.cell("E7").value = "おめでとう！"
    sheet.range("B7:E7").set_style_index(style_indices["highlight"])

    # C7 と D7 を結合
    sheet.range("C7:D7").merge()

    sheet.create_conditional_formatting(
        ranges=["A2:G2"],
        rules=[
            CfRule(
                type=CfType.NOT_CONTAINS_BLANKS,
                formula=[len_greater_than_zero_formula("A2")],
            )
        ],
        style=DifferentialFormat(fill=solid_fill(HEADER_FILL_HEX)),
    )


def build_workbook() -> SpreadsheetArtifact:
    """両方のシートを埋めたスコアボードのブックを作成する。"""

    artifact = SpreadsheetArtifact("GamesSimpleStyling")
    style_indices = create_styles(artifact)

    populate_first_game_sheet(artifact, style_indices)

    return artifact


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="GamesSimpleStyling ブックの JSON を生成します")
    parser.add_argument(
        "--output",
        type=Path,
        help=("出力先ファイル（任意）。未指定の場合は workbook.to_dict() を標準出力に表示します。"),
    )
    parser.add_argument(
        "--format",
        choices=["json", "bin", "xlsx"],
        default="json",
        help="保存時の出力形式。",
    )
    parser.add_argument(
        "--render",
        action="store_true",
        default=False,
        help="ブックを PNG 画像としてレンダリングします。",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    artifact = build_workbook()
    output_format = args.format

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if output_format == "json":
            file_type = FileOutputType.C_STAR_PROTO_JSON
        elif output_format == "bin":
            file_type = FileOutputType.C_STAR_PROTO_BINARY
        elif output_format == "xlsx":
            file_type = FileOutputType.XLSX
        else:
            raise ValueError(f"Invalid output type: {output_format}")

        path = artifact.save(
            file_type=file_type,
            filename=args.output,
            overwrite=True,
        )
        print("ブックを保存しました:", path)
    else:
        workbook_dict = artifact.to_dict()
        print("ブックを作成しました: to_dict()")
        pprint(workbook_dict)

    if args.render:
        render_paths = artifact.render()
        print("ブックをレンダリングしました:", render_paths)


if __name__ == "__main__":
    main()
