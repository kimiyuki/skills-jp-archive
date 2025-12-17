"""例: 既存のスプレッドシートを読み込み、編集を始める。"""

from __future__ import annotations

from pathlib import Path
from pprint import pprint

from artifact_tool import SpreadsheetArtifact

FILE_PATH = "sample_xlsx/cell_style_examples.xlsx"

"""
スプレッドシートを読み込み、いくつかの情報を読み取るシンプルな例。
"""


def main() -> None:
    file_path = Path(__file__).resolve().parent / FILE_PATH

    # 新しいスプレッドシート artifact を作成
    artifact = SpreadsheetArtifact.read(file_path=file_path)

    assert artifact.artifact_id == "cell_style_examples"

    # artifact を読む
    sheet_names = artifact.sheets()
    print("==シート名:")
    print(sheet_names)

    # 既存の状態を確認し、PNG にレンダリングする
    first_sheet = artifact.sheet(sheet_names[0])
    assert first_sheet.name == "Cell Styles"
    rendered_sheet_path = first_sheet.render()
    print(f"シートをレンダリングしました: {rendered_sheet_path}")

    print("\n==読み込んだスプレッドシートのサマリ:")
    summary = artifact.summary()
    pprint(summary)
    """
    SpreadsheetSummary(artifact_id='cell_style_examples',
                   sheets=[SpreadsheetSheetSummary(name='Cell Styles',
                                                   filled_rows=36,
                                                   filled_columns=5,
                                                   minimum_range_filled='A1:E47',
                                                   min_row_idx=1,
                                                   max_row_idx=47,
                                                   min_column_idx=1,
                                                   max_column_idx=5,
                                                   min_column_letter='A',
                                                   max_column_letter='E',
                                                   first_row_address_range='A1:E1')],
    """

    # 先頭行だけをレンダリング
    first_row_address_range = summary.sheets[0].first_row_address_range
    assert first_row_address_range is not None
    rendered_first_row = first_sheet.range(first_row_address_range).render()
    print(f"先頭行をレンダリングしました: {rendered_first_row}")

    print("\n==セル B7 の情報を読み取る")
    print(f"B7 の値: {first_sheet.cell('B7').value}")
    style_summary = first_sheet.cell("B7").format_summary()
    print("B7 の有効スタイル", style_summary.effective_cell_format)
    print("B7 の塗り", style_summary.fill)
    print("B7 のフォント", style_summary.font)
    print("B7 の罫線", style_summary.border)
    print("B7 の数値書式", style_summary.number_format)

    # スプレッドシートをファイルに保存する
    # モデル側は artifact.save() でカレントディレクトリへ保存してもよい
    output_path = Path("/tmp") / f"{artifact.artifact_id}.bin"
    path = artifact.save(
        filename=output_path,  # optional, e.g. set it to Path("/home/oai/share/file.bin")
        overwrite=True,
    )

    print("\n==スプレッドシートを proto 形式で保存しました:")
    print(path)

    # proto 形式で読み戻して dict を比較し、元と同一であることを確認する
    assert SpreadsheetArtifact.read(path).to_dict() == artifact.to_dict()

    # xlsx にエクスポートする
    exported_path = artifact.export()
    print(f"スプレッドシートをエクスポートしました: {exported_path}")
    assert exported_path.exists()


if __name__ == "__main__":
    main()
