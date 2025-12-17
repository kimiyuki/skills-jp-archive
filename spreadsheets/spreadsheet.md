# `SpreadsheetArtifact`
このガイドは、artifact tool を使ってスプレッドシートを作成/編集する方法を説明します。主要モデルと機能の要約を含みます。

## インポート
```
from artifact_tool import SpreadsheetArtifact
from artifact_tool.spreadsheet import SpreadsheetSheet, SpreadsheetCellRangeRef, SpreadsheetCellRef

# 高度なヘルパーは専用サブモジュールで提供されます。例:
from artifact_tool.spreadsheet.formatting import RangeFormat, RangeTextStyle, RangeNumberFormat, RangeAlignment, RangeFill, RangeBorder
from artifact_tool.spreadsheet.formatting import Underline, HorizontalAlignment, VerticalAlignment, TextWrapOption
from artifact_tool.spreadsheet.conditional_formatting import ConditionalFormatCollection, CfType
from artifact_tool.spreadsheet.tables import SpreadsheetTable
from artifact_tool.spreadsheet.charts import SpreadsheetSheetCharts
from artifact_tool.spreadsheet.types import SpreadsheetCalculationErrorType, SpreadsheetCellValueType

```

## モデル

### 主要モデル

```
SpreadsheetArtifact                 # 1つのブック（ワークブック）ファイルを表す
├─ SpreadsheetSheet                 # ブック内のシートを表す
│  └─ SpreadsheetCellRef            # シート内のセルを表す（例: "A1"）
│  └─ SpreadsheetCellRangeRef       # シート内のセル範囲を表す（例: "A1:B2"）
```

#### 新しいスプレッドシートを作成する

```
from artifact_tool import SpreadsheetArtifact

# 新しいスプレッドシートを作成
artifact = SpreadsheetArtifact("Workbook1")
sheet = artifact.sheet("Start")             # SpreadsheetSheet
A1_cell = sheet.cell("A1")                  # SpreadsheetCellRef
A2_B2_range = sheet.range("A2:B2")          # SpreadsheetCellRangeRef

A1_cell.value = 4
A2_B2.values = [[5, "vicky"]]
sheet.cell("A3").formula = "=A1+5"
```

#### 既存の xlsx から読み込む

```
# 既存の xlsx を読み込む
artifact = SpreadsheetArtifact.load("/path/to/file.xlsx")

# サマリを取得
summary = artifact.summary()
num_sheets = len(summary.sheets)

# シートを走査してデータを見る
existing_sheet_names = artifact.sheets()
sheets = []
for sheet_name in existing_sheet_names:
   sheet = artifact.sheet[sheet_name]
   sheets.append(sheet)
   range = sheet.minimum_range()
   range.values       # 値をすべて読む
   range.formulas     # 数式をすべて読む
   range.data         # 数式があれば数式、なければ値を読む

   # データを分析/処理する

# 追加の分析用に新しいシートを作る
analytics_sheet = artifact.create_sheet("analaytics")
analytics_sheet.range("A1:C1").set_values([["Source", "Summary", "Rating"]])

# ...

```

### 仮想レンジ参照（Virtual range references）

各 `Ref` クラス（`SpreadsheetCellRef`, `SpreadsheetCellRangeRef`）は、シート内のセル/レンジを読み書きしやすくするモデルで、`VirtualRangeRef` のサブクラスです。`VirtualRangeRef` は次のような統一的な関数群を提供します。

```
# 値
ref.set_value()                  # None を「クリア」として、範囲内の全セルを同じ値に設定
ref.set_values()                 # 2次元行列（list[list[...]]）で範囲内の値を設定
ref.values =                     # セッター（set_values と同等）
ref.get_values()                 # 値の 2D 配列を取得（list[list[SpreadsheetCellValueType]]）
ref.values                       # ゲッター（get_values と同等）

# リッチテキスト
ref.set_rich_text()              # 範囲内の各セルにインラインのリッチテキスト run を設定

# 数式
ref.set_formula()                # "" を「クリア」として、範囲内の全セルに同じ数式を設定
ref.formulas =                   # セッター（set_formulas と同等）
ref.get_formulas()               # 指定セルの数式を 2D 配列で取得（list[list[str]]）
ref.formulas                     # ゲッター（get_formulas と同等）

# データ（数式または値）
ref.get_data()                  # 数式が設定されていれば数式、なければセル値を返す 2D 配列を返す

# スタイル
ref.format                       # この範囲の `RangeFormat` を返す（詳細はその先のメソッドへ）
ref.conditional_formats          # この範囲の `ConditionalFormatCollection` を返す（詳細はその先のメソッドへ）
ref.render()                     # 範囲を画像としてレンダリングし、そのパスを返す

```

全関数は `cell_range_ref.py` を参照してください。LLM として利用する場合、利用可能なメソッド/シグネチャ/入力は `artifact_tool_spreadsheets_api.md` を参照してください。

利用/返却されるモデル定義は以下にあります：

```
models/
 └─ spreadsheets/              # 追加の Spreadsheet モデル
   └─ cell_format_summary.py   # セル書式を読みやすくするための dataclass 群
   └─ cell_range_ref.py        # VirtualRangeRef（.set_values, .set_formulas 等）を含む
   └─ conditional_format.py    # 条件付き書式を追加/閲覧するモデル
   └─ format.py                # セル/範囲の書式（太字、塗り、数値書式等）を設定するモデル
```

### 値（Values）
値としてサポートする型は `bool`, `int`, `float`, `datetime`, `str` です。`numbers.Real`, `numbers.Integral`,
[`decimal.Decimal`](https://docs.python.org/3/library/decimal.html),
[`typing.SupportsInt`](https://docs.python.org/3/library/typing.html#typing.SupportsInt),
[`typing.SupportsFloat`](https://typing.readthedocs.io/en/latest/spec/protocol.html#typing-supportsfloat)
などの「数値っぽい」オブジェクトは、適切なネイティブ Python スカラへ自動変換されます。
つまり、NumPy の整数/浮動小数スカラ（`numpy.int64`, `numpy.float64`）、`Decimal`、`__int__`/`__float__` を実装したカスタムクラス等は、
追加のハンドリングなしでセル値として扱えます。

これは `artifact_tool/types/spreadsheet_types.py` の型エイリアス `SpreadsheetCellValueType` で表現されています。

### リッチテキスト（Rich text）
セルまたは範囲に対して `set_rich_text` を呼び出すと、インラインのリッチテキストを作成できます。
単一セルには run 定義のリスト、複数セル範囲には行列（2D）を渡します。各 run 定義は次のキーを使います：

- `t`（必須）：run のテキスト
- `b`：太字（bool）
- `i`：斜体（bool）
- `u`：下線文字列（例：`"single"`, `"double"`）
- `fs`：ポイント単位のフォントサイズ
- `c`：フォント色（`"#RRGGBB"` または `AARRGGBB`）

例：

```
sheet.cell("A1").set_rich_text(
    [
        {"t": "prefix "},
        {"t": "bold", "b": True},
        {"t": " and "},
        {"t": "big red", "fs": 24, "c": "#FF0000"},
        {"t": " with underline", "u": "single"},
    ]
)
```

高度な利用者は、既存の `TextRun`/`TextStyle` proto を渡したり、`id` や `hyperlink` のような追加フィールドを含めたりもできます。

### 数式（Formulas）
数式は、セル/範囲を取得して `.formula` セッターで設定します。数式は `=` で始まり、Excel が実際にサポートする数式を設定してください（例：`"=SUM(A1:B1)"`）。
ただし、計算結果を読み取り検証するための artifact_tool の計算エンジンは、全数式のうち一部（約 400 関数）のみサポートします。
一般的な Excel 関数の多くは計算できますが、すべてではありません。とはいえ、エンジンが未対応でも、Excel 的に有効な数式なら保存して XLSX にエクスポートできます。

計算エンジンが未対応の（ただし Excel としては有効な）数式を設定した場合、セルの値はエラー（例：`"#NAME?"`）になり、「その関数が未対応」であることを示します。
一方、XLSX へエクスポートして Excel で開けば、正しく計算されます。

計算対応関数の全リストは `artifact_tool_spreadsheet_formulas.md` を参照してください。

計算エラーの確認方法：
- `SpreadsheetCellRef.is_calculation_error()`：セル値がエラーかどうか
- `SpreadsheetCellRef.get_calculation_error_message()`：エラーメッセージ（エラー時）

セルの値が計算エラーでなければ、（`recalculate=False` で設定していない限り）計算後の結果値になります。
例：`sheet.set_cell(address, value, recalculate=False)`。

```
spreadsheet = SpreadsheetArtifact("MySpreadsheet")
first_sheet = spreadsheet.sheet("FirstSheet")

A1 = first_sheet.cell("A1")
range = first_sheet.range("A2:C2")

A1.formula = "=1+2"
range.formulas = [["=1+2", "=2+3", "=SUM(A2:B2)"]]
```

現時点で「計算」には未対応だが、生成される xlsx ではサポートされる既知の数式：
- `IRR`
- `QUARTILE` / `QUARTILE.EXC` / `QUARTILE.INC`
- `XIRR`
- `LET`, `SEQUENCE`, `TEXTJOIN`, `UNIQUE`, `SORT`, `VSTACK`, `HSTACK` のようなモダンな動的配列関数
- `AVERAGEIFS`
- `INDIRECT`
- `CELL`
- `INDIRECT`
- `BYCOL`, `BYROW`, `CHOOSECOLS`, `CHOOSEROWS`
- `GROUPBY`
- `TAKE`
- `PERCENTILE` / `PERCENTILE.INC`
- `LAMBDA`
- `GETPIVOTDATA`

相対 named expressions
UI メタデータ（例：SUBTOTAL のための非表示行）を関数が利用することはできません。

<b>`=TEXT(A1, <format string>)` 数式関数の制約</b>

すべての書式オプションがサポートされているわけではありません。
例：日付書式は一部のみ（`hh`, `mm`, `ss`, `am`, `pm`, `a`, `p`, `dd`, `yy`, `yyyy`）。

TEXT 関数内での通貨書式は非対応です。

許可例：`=TEXT(A1,"dd-mm-yy")`

#### 数式のエラー
セルで計算エラーが発生したかどうかは次のように確認できます：
```
cell.is_calculation_error() # bool を返す
cell.get_calculation_error_message()  # エラーメッセージ（なければ None）

# 範囲の値をまとめて取得して、エラー値を直接見ることもできます
range.values      # 値の 2D 配列
```

値がエラーかどうかは `SpreadsheetCalculationErrorType.is_calculation_error(value)` で判定できます。
エラーは通常 `"#"` で始まり、`'?'` または `!'` で終わります。例：`"#N/A"`（値なし）や `"#NAME?"`（関数未対応）。

### 数式内のセル参照
数式は他セルを参照できます。例：
```
A1.formula = "=A1+B2"
```

#### サポートする参照種別
1. 相対参照：現シートの `=A1`、または Sheet2 の A1 を指す `='Sheet2'!A1`
2. 絶対参照：`=$A$1` または `=Sheet2!$A$1`
3. 混在参照：`=$A1` または `=Sheet2!$A1`
4. 範囲参照：`=A1:B2` または `=Sheet2!A1:B2`

別シートのセル/範囲を参照する場合は、次の構文でシート名を指定します：

`=SheetName!CellReference`

シート名に [A-Za-z\u00C0-\u02AF0-9_] 以外の文字が含まれる場合は、シングルクォートで囲む必要があります。例：
`='My Sheet'!A1`

#### 非対応の参照
- 異なるタイプの範囲参照を混在できない（例：`=A1:B`）。
- named expressions
- 多段の範囲参照（例：`=A1:B2:C3`）。

### 読み取り（Reading）

主要モデルには、スプレッドシート内のデータを読み取るためのヘルパー関数が多数あります。全メソッドは `spreadsheets_api.md` を参照してください。

例：

```
# データが入っている最小/最大の行・列などを含むシートサマリを返す
sheet.summary()

# セルの値/数式/スタイルインデックス等を読む
cell.value
cell.formula
cell.style_index
cell.data

# 範囲の値/数式/スタイルインデックス等を読む
range.values()
range.formulas()
range.style_indices
range.get_data()
```

## スタイル（Styling）

次のスタイル機能をサポートします：

- セル書式：`VirtualRangeRef.format()` と `RangeFormat` を参照
  - テキストスタイル（フォント、下線等）、塗り、数値書式、罫線、配置（縦/横）などを設定する
  - 内容がはみ出す場合に備えて、折り返し（wrap text）も設定できる
- 条件付き書式：シート内の範囲に条件付き書式を作成できる
  - 条件付き書式コレクションの取得：
    - `cf_collection = range.conditional_formatting`
    - `cd_collection.add(...)`
  - シート上の条件付き書式を一覧する：`SpreadsheetSheet.get_conditional_formatting()`
  - 条件付き書式の削除：シート側で `SpreadsheetSheet.delete_conditional_formatting()` を呼ぶ必要がある
- セルの結合/結合解除：仮想参照範囲に対する `merge()` / `unmerge()`
  - 読み取り用ヘルパーとして `is_merged()` / `has_merged_cells()` などがある
- 列幅の設定
  - `SpreadsheetSheet.set_column_widths(30, "A:C")`：指定列に同じ幅を設定
  - `SpreadsheetSheet.set_column_widths_bulk({"B:D": 100, "F": 150})`：辞書で列幅を一括設定
  - `SpreadsheetSheet.get_column_width()`：指定アドレスの列幅を取得
  - `SpreadsheetSheet.default_col_width()`：シート全体の既定列幅を取得
  - `SpreadsheetSheet.set_sheet_styles()`：既定列幅を設定
- 行高の設定
  - `SpreadsheetSheet.default_row_height()`
  - `SpreadsheetSheet.set_row_height()`：単一行インデックスに行高を設定
  - `SpreadsheetSheet.set_row_heights()`：アドレス範囲内の全行に行高を設定
  - `SpreadsheetSheet.set_row_heights_bulk()`：辞書で行高を一括設定
  - `SpreadsheetSheet.set_sheet_styles()`：既定行高を設定
- グリッド線の設定
  - `SpreadsheetSheet.show_grid_lines`：グリッド線が表示されているか
  - `SpreadsheetSheet.show_grid_lines = <bool>`：表示/非表示を設定

### セル書式（Cell formatting）

```
spreadsheet = SpreadsheetArtifact.read("/path/to/file.xlsx")
A1_to_C5 = spreadsheet.sheet("FirstSheet").range("A1:C5")

# ここにあるテキストをすべて折り返す
A1_to_C5.format.wrap()                                      # wrap モードに設定
A1_to_C5.format.unwrap()                                    # auto モードに設定
A1_to_C5.format.wrap_text = TextWrapOption.WRAP

# テキストスタイルの設定
A1_to_C5.format.text_style                                  # RangeTextStyle を返す
A1_to_C5.format.text_style.bold = True                      # 範囲内すべてを太字
A1_to_C5.format.text_style.font_size = 13                   # フォントサイズを 13 に設定
A1_to_C5.format.text_style.font_size                        # フォントサイズを読む
# テキストスタイルのフィールドをまとめて設定
A1_to_C5.format.text_style.set(bold=True, font_size=13, font_face=FontFace(typeface="Calibri", scheme="minor", family=2))

# 罫線の設定
A1_to_C5.format.borders                                     # RangeBorder を返す
A1_to_C5.format.borders.left = BorderLine(style="thin")     # 左罫線を thin に設定
A1_to_C5.format.borders.left                                # 左罫線を読む

# 塗りの設定
A1_to_C5.format.fill                                        # RangeFill を返す
A1_to_C5.format.fill.set_solid_color("#797979")             # 範囲内すべての塗り色を設定
A1_to_C5.format.fill.color                                  # 色を読む

# 配置の設定
A1_to_C5.format.alignment                                   # RangeAlignment を返す
A1_to_C5.format.alignment.vertical = VerticalAlignment.TOP  # 垂直方向を上寄せに設定

# 数値書式の設定
A1_to_C5.format.number_format                               # RangeNumberFormat を返す
A1_to_C5.format.number_format.format_code = "m/d/yy"        # 日付書式を設定
A1_to_C5.format.number_format.format_code                   # 書式コードを読む
```

より多くの例は `examples` ディレクトリを参照してください。
`styling_spreadsheets.py` が取り掛かりとして良い場所で、`features` ディレクトリには罫線設定など特定機能の例が入っています。

### セル/範囲に適用される書式を理解するには

スプレッドシートの書式は適用順序に基づいて評価され、書式が重なり得ます。また、条件が真のときは条件付き書式が通常のセル書式より優先されます。
実際にどのように見えるかを確認したい場合は、`render()` を使って画像で確認してください。

セルの書式を知りたいだけなら `CellFormatSummary` を使えますが、条件付き書式がある場合、実際のレンダリングとは一致しないことがあります。
このため `render()` を推奨します。

```
# 見た目を確認するためにレンダリングする
artifact.render()
sheet.render()
range.render()

# セルレベルの書式設定を読む
format_for_range.format_summary()
```

## テーブル（Tables）

`SpreadsheetSheet` には、テーブルを表示/取得/追加/削除するためのメソッドがあります：

- `tables()`
- `get_table()`
- `add_table()`
- `delete_table()`

## チャート（Charts）

シート上のチャートを扱うために、`SpreadsheetSheet#charts` プロパティを提供します。

- 既存チャートの列挙：`for chart in sheet.charts: ...`
- 特定チャートの取得：`sheet.charts.get(id="id-123anbs")` / `sheet.charts[0]`
- 特定チャートの削除：`sheet.charts.delete(id="id123ansb")` / `del sheet.charts[0]`
- 新しいチャートの作成：`sheet.charts.add(...)`

### 新しいチャートを作成する

```python
from oaiproto.coworker.pptx.chart_pb2 import Chart, LegendPosition

...

# チャートのラベル（カテゴリ）と値として使う範囲を用意する
labels = sheet.range("A2:A5")
values1 = sheet.range("B2:B5")
values2 = sheet.range("C2:C5")

# セル範囲 E2:I14 に縦棒グラフを追加する
chart1 = sheet.charts.add(
   sheet.range("E2:I14"),
   Chart.ChartType.CHART_TYPE_BAR,
   title="Chart Title",
)
chart1.add_series("Series 1 Title", categories_range=labels, values_range=values1)
chart1.add_series("Series 2 Title", categories_range=labels, values_range=values2)

# 凡例を表示し、右側に配置する
chart1.legend.visible = True
chart1.legend.position = LegendPosition.LEGEND_POSITION_RIGHT
```

さまざまなチャートタイプの詳細は examples を参照してください。

## ピボットテーブル（Pivot Tables）

既存のピボットテーブルは（シートをレンダリングすることで）閲覧できますが、編集や新規作成は現状サポートされていません。

## データテーブル（Data Tables）

現状サポートされていません。そのため、`=TABLE(row_input_cell, column_input_cell)` のような数式を設定すると、正しくレンダリングされず `#VALUE!` または `#N/A` などのエラーになります。

## 非対応 / 制約（Not Supported / Limitations）

- 構造化参照（「テーブル」またはデータテーブル）例：`=TABLE()`
- 3D 参照
- 定数配列または動的配列
- 非同期関数

## コード例（Code Examples）

以下は最初の一歩としての簡単なスクリプトです。より具体的な内容は `examples` ディレクトリを参照してください。

```
# スプレッドシートを作成
spreadsheet = SpreadsheetArtifact()
sheet1 = spreadsheet.sheets("sheet1")  # SpreadsheetSheet
B2 = sheet1.cell("B2")                 # SpreadsheetCellRef
A1_B2 = sheet1.range("A1:B2")          # SpreadsheetCellRangeRef

# 設定と取得
A1_B2.values = [["Name", "Age"], ["Vicky", 1]]
B2.value # 1

# レンダリングとエクスポート
output_image_file = spreadsheet.render()
output_xlsx = spreadsheet.export()

# 既存ファイルの読み込み
spreadsheet_imported = SpreadsheetArtifact.read("/path/to/file.xlsx")
```

### API 仕様

完全な API は `artifact_tool_spreadsheets_api.md` に記載されています。全クラスの利用可能な関数がすべて含まれます。
