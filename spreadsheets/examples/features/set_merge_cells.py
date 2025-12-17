from pathlib import Path

from artifact_tool import FileOutputType, SpreadsheetArtifact


def main() -> None:
    spreadsheet = SpreadsheetArtifact("Scores")
    sheet = spreadsheet.create_sheet("MonsterBattle")

    sheet.range("B2:D2").set_values([["Monster", "Level", "Info"]])
    sheet.range("B3:D4").set_values(
        [["Lizardman", "100", "Fire type"], ["Hydra", "90", "Water type"]]
    )

    B5_to_D5_range = sheet.range("B5:D5")
    B5_to_D5_range.merge()

    # 結合後は、範囲そのものを更新するか、左上セルに設定して値を編集できる
    B5_to_D5_range.set_value("勝者（未定）")
    sheet.cell("B5").set_value("勝者（未定） v2")

    # 結合セルに書式を設定する
    B5_to_D5_range.format.fill.set_solid_color("#E8E4F7")  # lavender

    # レンダリング
    output_dir = Path(__file__).resolve().parent / "golden_rendered_images" / "set_merge_cells"
    output_path = spreadsheet.render(output=output_dir)
    print(f"スプレッドシートをレンダリングしました（F6 まで）: {output_path}")

    spreadsheet.save(
        file_type=FileOutputType.C_STAR_PROTO_JSON,
        filename=output_dir / "workbook__auto.json",
        overwrite=True,
    )

    # Export
    # output_path = spreadsheet.export()
    # print(f"スプレッドシートをエクスポートしました: {output_path}")


if __name__ == "__main__":
    main()
