"""例: 新しいスプレッドシートを作成し、シート追加・セル設定・範囲読み取りを行う。"""

# ruff: noqa: I001
from __future__ import annotations
from pprint import pprint

from artifact_tool import SpreadsheetArtifact

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)


def main() -> None:
    # 新しいスプレッドシート artifact を作成
    spreadsheet = SpreadsheetArtifact("AwesomeCompany")

    # 既存の状態を確認
    spreadsheet.get_sheet("Overview")  # None

    overviews_sheet = spreadsheet.create_sheet("Overview")
    employees_sheet = spreadsheet.create_sheet("Employees")

    overviews_sheet.cell("A1").value = "Description"
    overviews_sheet.cell("A2").value = "Awesome Company Report"

    # range ヘルパーでヘッダーを書く
    employees_sheet.range("A1:D1").set_values([["Title", "Name", "Address", "Score"]])  # row 1
    employees_sheet.range("A2:D4").set_values(
        [
            ["Engineer", "Vicky", "90 50th Street", 98],  # row 2
            ["Manager", "Alex", "500 Market Street", 92],  # row 3
            ["Designer", "Jordan", "200 Pine Street", 88],  # row 4
        ]
    )

    print("\n次の構造で基本的なスプレッドシートテンプレートを作成します:")
    pprint(spreadsheet.to_dict())

    print("合計行（SUM 数式）を追加します")

    # 1 行空けて SUM 数式セルを追加
    employees_sheet.cell("A6").set_value("Total Score")
    employees_sheet.cell("D6").formula = "=SUM(D2:D4)"
    assert employees_sheet.formula("D6") == "=SUM(D2:D4)"
    assert employees_sheet.cell("D6").data == "=SUM(D2:D4)"

    employees_sheet.recalculate()
    assert employees_sheet.cell("D6").value == 278
    assert employees_sheet.cell("D6").data == "=SUM(D2:D4)"

    # ブラケット記法で編集
    print("Vicky の役職を Standing Desk Operator に更新します")
    employees_sheet.cell("A2").value = "Standing Desk Operator"

    print("Alex の名前を Alex V2 に、住所を [private] address に更新します")
    employees_sheet.range("B3:C3").values = [["Alex V2", "[private] address"]]

    # 昇進用の新しい列を追加
    print("昇進フラグ用の新しい列を追加します")
    employees_sheet.range("E1:E4").set_values([["Promotion"], [True], [False], [True]])

    # Vicky が昇進扱いになっていることを確認
    assert employees_sheet.value("E2") is True
    assert employees_sheet.cell("E2").value is True

    # 作成した内容を読む
    print("\n==Overview シート（生データ）:")
    pprint(overviews_sheet.range("A1:E4").get_data())

    print("\n==Scores シート（生データ）:")
    pprint(employees_sheet.range("A1:E6").get_data())

    print("\n==Scores シート（値）:")
    pprint(employees_sheet.range("A1:E6").values)

    print("\n==Scores シート（辞書）:")
    pprint(employees_sheet.to_dict())

    print("\n==シリアライズされたブック（辞書）:")
    pprint(spreadsheet.to_dict())

    print("\n==シリアライズされたブックの長さ:")
    pprint(len(spreadsheet.to_json()))

    # 最終スプレッドシートをレンダリング
    render_path = spreadsheet.render()
    print(f"スプレッドシートをレンダリングしました: {render_path}")

    # カレントディレクトリにバイナリ形式で保存
    proto_path = spreadsheet.save()
    print(f"スプレッドシートの proto を保存しました: {proto_path}")

    export_path = spreadsheet.export()
    print(f"スプレッドシートをエクスポートしました: {export_path}")


if __name__ == "__main__":
    main()
