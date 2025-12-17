"""例: 新しいスプレッドシートを作成し、シート追加・セル設定・範囲読み取りを行う。"""

from __future__ import annotations

from pprint import pprint

from oaiproto.coworker.pptx.utils_pb2 import Color, Fill
from oaiproto.coworker.xlsx.spreadsheet_pb2 import BorderLine, CfRule

from artifact_tool import SpreadsheetArtifact
from artifact_tool.spreadsheet.conditional_formatting import CfType, len_greater_than_zero_formula
from artifact_tool.spreadsheet.formatting import HorizontalAlignment


def main() -> None:
    # 新しいスプレッドシート artifact を作成
    spreadsheet = SpreadsheetArtifact("Scores")
    first_sheet = spreadsheet.sheet("FirstGame")
    B2_E2_range = first_sheet.range("B2:E2")

    # 4 列（名前、ゲーム1、ゲーム2、合計）のスプレッドシートを作る
    # 先頭行のスタイル設定と列幅調整を行う
    # 4 行分のデータを入れ、最後の行は結合して合計（数式）を入れる

    # 先頭行（ヘッダー）を設定
    first_sheet.set_column_widths("B:E", 20)
    B2_E2_range.set_values([["名前", "ゲーム1 スコア", "ゲーム2 スコア", "合計スコア"]])
    B2_E2_range.conditional_formats.add(
        rules=[
            CfRule(type=CfType.NOT_CONTAINS_BLANKS, formula=[len_greater_than_zero_formula("A2")])
        ],
        fill=Fill(
            type="FILL_TYPE_SOLID",
            color=Color(type="COLOR_TYPE_RGB", value="FFB7E1CD"),
        ),
    )

    first_sheet.range("B3:E6").set_values(
        [
            ["Vicky", 50, 60, 110],
            ["John", 40, 50, 90],
            ["Jane", 30, 40, 70],
            ["Jim", 20, 30, 50],
        ]
    )

    B9_E9_range = first_sheet.range("B9:E9")

    B9_E9_range.merge()
    B9_E9_range.set_formula("=SUM(E3:E6)")  # 合計スコア（数式）

    # 最終行を太字＋罫線で強調
    B9_E9_range.format.text_style.bold = True
    B9_E9_range.format.borders.set(
        left=BorderLine(style="thin"),
        right=BorderLine(style="thin"),
        top=BorderLine(style="thin"),
        bottom=BorderLine(style="thin"),
    )
    B9_E9_range.format.alignment.horizontal = HorizontalAlignment.CENTER

    render_path = spreadsheet.render()
    print(f"スプレッドシートをレンダリングしました: {render_path}")

    export_path = spreadsheet.export()
    print(f"スプレッドシートをエクスポートしました: {export_path}")

    print("\n==シリアライズされたブック（辞書）:")
    pprint(spreadsheet.to_dict())


if __name__ == "__main__":
    main()
