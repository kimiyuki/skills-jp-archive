# Artifact Tool: サポートされるスプレッドシート数式
*Generated on 12/06/2025 at 6:58 +0000*

これは artifact_tool の再計算において、サポート/未サポートの数式関数の一覧です。
未サポートの関数でもセルの数式として設定すること自体はできますが、artifact_tool 上では正しく計算されず、
#NAME? や #ERROR? のようなエラーになります。ただし、エクスポート後に Excel 等で開くと動作する場合があります。

数式数: 520（実装: 399、未実装: 121）

| 関数名 | カテゴリ | 説明 | 実装 |
|---|---|---|---|
| ABS | 数学/三角関数 | 数値の絶対値を返す（Returns the absolute value of a number） | Yes |
| ACCRINT | 財務 | 未収利息 for a 定期利息を支払う証券を返す（Returns the accrued interest for a security that pays periodic interest） | Yes |
| ACCRINTM | 財務 | 未収利息 for a 満期時に利息を支払う証券を返す（Returns the accrued interest for a security that pays interest at maturity） | No |
| ACOS | 数学/三角関数 | 数値の逆余弦を返す（Returns the arccosine of a number） | Yes |
| ACOSH | 数学/三角関数 | 数値の逆双曲線余弦を返す（Returns the inverse hyperbolic cosine of a number） | Yes |
| ACOT | 数学/三角関数 | 数値の逆余接を返す（Returns the arccotangent of a number） | Yes |
| ACOTH | 数学/三角関数 | 数値の双曲線逆余接を返す（Returns the hyperbolic arccotangent of a number） | Yes |
| ADDRESS | 検索/参照 | reference as テキスト to a single セル in a ワークシートを返す（Returns a reference as text to a single cell in a worksheet） | No |
| AGGREGATE | 数学/三角関数 | 集計 in a リスト or データベースを返す（Returns an aggregate in a list or database） | Yes |
| AMORDEGRC | 財務 | 減価償却費 for each 会計期間 by using a 減価償却係数を返す（Returns the depreciation for each accounting period by using a depreciation coefficient） | No |
| AMORLINC | 財務 | 減価償却費 for each 会計期間を返す（Returns the depreciation for each accounting period） | No |
| AND | 論理 | all of its arguments are TRUEなら TRUE を返す（Returns TRUE if all of its arguments are TRUE） | Yes |
| ARABIC | 数学/三角関数 | ローマ数字をアラビア数字, as a 数値に変換する（Converts a Roman number to Arabic, as a number） | Yes |
| AREAS | 検索/参照 | areas in a referenceの数を返す（Returns the number of areas in a reference） | No |
| ARRAYTOTEXT | 文字列 | テキスト 値 from any specified 範囲の配列を返す（Returns an array of text values from any specified range） | No |
| ASC | 文字列 | Changes full-width (double-byte) English letters or katakana within a character 文字列 to half-width (single-byte) characters（Changes full-width (double-byte) English letters or katakana within a character string to half-width (single-byte) characters） | No |
| ASIN | 数学/三角関数 | 数値の逆正弦を返す（Returns the arcsine of a number） | Yes |
| ASINH | 数学/三角関数 | 数値の逆双曲線正弦を返す（Returns the inverse hyperbolic sine of a number） | Yes |
| ATAN | 数学/三角関数 | 数値の逆正接を返す（Returns the arctangent of a number） | Yes |
| ATAN2 | 数学/三角関数 | 逆正接 from x- and y-coordinatesを返す（Returns the arctangent from x- and y-coordinates） | Yes |
| ATANH | 数学/三角関数 | 数値の逆双曲線正接を返す（Returns the inverse hyperbolic tangent of a number） | Yes |
| AVEDEV | 統計 | average of the absolute deviations of data points from their meanを返す（Returns the average of the absolute deviations of data points from their mean） | Yes |
| AVERAGE | 統計 | its argumentsのaverageを返す（Returns the average of its arguments） | Yes |
| AVERAGEA | 統計 | its arguments, including 数値, テキスト, and logical 値のaverageを返す（Returns the average of its arguments, including numbers, text, and logical values） | Yes |
| AVERAGEIF | 統計 | all the セル in a 範囲 that meet a given criteriaのaverage (arithmetic mean)を返す（Returns the average (arithmetic mean) of all the cells in a range that meet a given criteria） | Yes |
| AVERAGEIFS | 統計 | all セル that meet multiple criteriaのaverage (arithmetic mean)を返す（Returns the average (arithmetic mean) of all cells that meet multiple criteria） | Yes |
| BAHTTEXT | 文字列 | 数値をテキスト, using the ß (baht) currency formatに変換する（Converts a number to text, using the ß (baht) currency format） | No |
| BASE | 数学/三角関数 | 数値 into a テキスト representation with the given radix (base)を変換する（Converts a number into a text representation with the given radix (base)） | Yes |
| BESSELI | 工学 | modified Bessel function In(x)を返す（Returns the modified Bessel function In(x)） | Yes |
| BESSELJ | 工学 | Bessel function Jn(x)を返す（Returns the Bessel function Jn(x)） | Yes |
| BESSELK | 工学 | modified Bessel function Kn(x)を返す（Returns the modified Bessel function Kn(x)） | Yes |
| BESSELY | 工学 | Bessel function Yn(x)を返す（Returns the Bessel function Yn(x)） | Yes |
| BETA.DIST | 統計 | beta cumulative distribution functionを返す（Returns the beta cumulative distribution function） | Yes |
| BETA.INV | 統計 | cumulative distribution function for a specified beta distributionのinverseを返す（Returns the inverse of the cumulative distribution function for a specified beta distribution） | Yes |
| BETADIST | 互換性 | beta cumulative distribution functionを返す（Returns the beta cumulative distribution function） | Yes |
| BETAINV | 互換性 | cumulative distribution function for a specified beta distributionのinverseを返す（Returns the inverse of the cumulative distribution function for a specified beta distribution） | Yes |
| BIN2DEC | 工学 | binary 数値をdecimalに変換する（Converts a binary number to decimal） | Yes |
| BIN2HEX | 工学 | binary 数値をhexadecimalに変換する（Converts a binary number to hexadecimal） | Yes |
| BIN2OCT | 工学 | binary 数値をoctalに変換する（Converts a binary number to octal） | Yes |
| BINOM.DIST | 統計 | individual term binomial distribution 確率を返す（Returns the individual term binomial distribution probability） | Yes |
| BINOM.DIST.RANGE | 統計 | trial result using a binomial distributionの確率を返す（Returns the probability of a trial result using a binomial distribution） | Yes |
| BINOM.INV | 統計 | smallest 値 for which the cumulative binomial distribution is less than or equal to a criterion 値を返す（Returns the smallest value for which the cumulative binomial distribution is less than or equal to a criterion value） | Yes |
| BINOMDIST | 互換性 | individual term binomial distribution 確率を返す（Returns the individual term binomial distribution probability） | Yes |
| BITAND | 工学 | two 数値の'Bitwise And'を返す（Returns a 'Bitwise And' of two numbers） | Yes |
| BITLSHIFT | 工学 | 値 数値 shifted left by shift_amount bitsを返す（Returns a value number shifted left by shift_amount bits） | Yes |
| BITOR | 工学 | 2 数値のbitwise ORを返す（Returns a bitwise OR of 2 numbers） | Yes |
| BITRSHIFT | 工学 | 値 数値 shifted right by shift_amount bitsを返す（Returns a value number shifted right by shift_amount bits） | Yes |
| BITXOR | 工学 | two 数値のbitwise 'Exclusive Or'を返す（Returns a bitwise 'Exclusive Or' of two numbers） | Yes |
| BYCOL | 論理 | Applies a LAMBDA to each column and returns an 配列 of the results（Applies a LAMBDA to each column and returns an array of the results） | No |
| BYROW | 論理 | Applies a LAMBDA to each row and returns an 配列 of the results（Applies a LAMBDA to each row and returns an array of the results） | No |
| CALL | User defined functions that are installed with add-ins | Calls a procedure in a dynamic link library or code resource（Calls a procedure in a dynamic link library or code resource） | No |
| CEILING | 数学/三角関数 | 数値 to the nearest integer or to the nearest multiple of significanceを丸める（Rounds a number to the nearest integer or to the nearest multiple of significance） | Yes |
| CEILING.MATH | 数学/三角関数 | 数値 up, to the nearest integer or to the nearest multiple of significanceを丸める（Rounds a number up, to the nearest integer or to the nearest multiple of significance） | Yes |
| CEILING.PRECISE | 数学/三角関数 | 数値 the nearest integer or to the nearest multiple of significance. Regardless of the sign of the 数値, the 数値 is rounded upを丸める（Rounds a number the nearest integer or to the nearest multiple of significance. Regardless of the sign of the number, the number is rounded up.） | Yes |
| CELL | 情報 | セルのinformation about the formatting, location, or contentsを返す（Returns information about the formatting, location, or contents of a cell） | No |
| CHAR | 文字列 | character specified by the code 数値を返す（Returns the character specified by the code number） | Yes |
| CHIDIST | 互換性 | chi-squared distributionのone-tailed 確率を返す（Returns the one-tailed probability of the chi-squared distribution） | Yes |
| CHIINV | 互換性 | inverse of the one-tailed 確率 of the chi-squared distributionを返す（Returns the inverse of the one-tailed probability of the chi-squared distribution） | Yes |
| CHISQ.DIST | 統計 | cumulative beta 確率 density functionを返す（Returns the cumulative beta probability density function） | Yes |
| CHISQ.DIST.RT | 統計 | chi-squared distributionのone-tailed 確率を返す（Returns the one-tailed probability of the chi-squared distribution） | Yes |
| CHISQ.INV | 統計 | cumulative beta 確率 density functionを返す（Returns the cumulative beta probability density function） | Yes |
| CHISQ.INV.RT | 統計 | inverse of the one-tailed 確率 of the chi-squared distributionを返す（Returns the inverse of the one-tailed probability of the chi-squared distribution） | Yes |
| CHISQ.TEST | 統計 | test for independenceを返す（Returns the test for independence） | Yes |
| CHITEST | 互換性 | test for independenceを返す（Returns the test for independence） | Yes |
| CHOOSE | 検索/参照 | Chooses a 値 from a リスト of 値（Chooses a value from a list of values） | Yes |
| CHOOSECOLS | 検索/参照 | specified columns from an 配列を返す（Returns the specified columns from an array） | No |
| CHOOSEROWS | 検索/参照 | specified rows from an 配列を返す（Returns the specified rows from an array） | No |
| CLEAN | 文字列 | Removes all nonprintable characters from テキスト（Removes all nonprintable characters from text） | Yes |
| CODE | 文字列 | numeric code for the first character in a テキスト 文字列を返す（Returns a numeric code for the first character in a text string） | Yes |
| COLUMN | 検索/参照 | referenceのcolumn 数値を返す（Returns the column number of a reference） | Yes |
| COLUMNS | 検索/参照 | columns in a referenceの数を返す（Returns the number of columns in a reference） | Yes |
| COMBIN | 数学/三角関数 | combinations for a given 数値 of objectsの数を返す（Returns the number of combinations for a given number of objects） | Yes |
| COMBINA | 数学/三角関数 | combinations with repetitions for a given 数値 of itemsの数を返す（Returns the number of combinations with repetitions for a given number of items） | Yes |
| COMPLEX | 工学 | real and imaginary coefficients into a complex 数値を変換する（Converts real and imaginary coefficients into a complex number） | Yes |
| CONCAT | 文字列 | Combines the テキスト from multiple 範囲 and/or strings, but it doesn't provide the delimiter or IgnoreEmpty arguments（Combines the text from multiple ranges and/or strings, but it doesn't provide the delimiter or IgnoreEmpty arguments.） | Yes |
| CONCATENATE | 互換性 | Joins two or more テキスト strings into one 文字列（Joins two or more text strings into one string） | Yes |
| CONFIDENCE | 互換性 | confidence interval for a population meanを返す（Returns the confidence interval for a population mean） | No |
| CONFIDENCE.NORM | 統計 | confidence interval for a population meanを返す（Returns the confidence interval for a population mean） | Yes |
| CONFIDENCE.T | 統計 | confidence interval for a population mean, using a Student's t distributionを返す（Returns the confidence interval for a population mean, using a Student's t distribution） | Yes |
| CONVERT | 工学 | 数値 from one measurement systemをanotherに変換する（Converts a number from one measurement system to another） | Yes |
| CORREL | 統計 | correlation coefficient between two data setsを返す（Returns the correlation coefficient between two data sets） | Yes |
| COS | 数学/三角関数 | 数値のcosineを返す（Returns the cosine of a number） | Yes |
| COSH | 数学/三角関数 | 数値の双曲線 cosineを返す（Returns the hyperbolic cosine of a number） | Yes |
| COT | 数学/三角関数 | angleのcotangentを返す（Returns the cotangent of an angle） | Yes |
| COTH | 数学/三角関数 | 数値の双曲線 cotangentを返す（Returns the hyperbolic cotangent of a number） | Yes |
| COUNT | 統計 | how many 数値 are in the リスト of argumentsを数える（Counts how many numbers are in the list of arguments） | Yes |
| COUNTA | 統計 | how many 値 are in the リスト of argumentsを数える（Counts how many values are in the list of arguments） | Yes |
| COUNTBLANK | 統計 | 数値 of blank セル within a 範囲を数える（Counts the number of blank cells within a range） | Yes |
| COUNTIF | 統計 | 数値 of セル within a 範囲 that meet the given criteriaを数える（Counts the number of cells within a range that meet the given criteria） | Yes |
| COUNTIFS | 統計 | 数値 of セル within a 範囲 that meet multiple criteriaを数える（Counts the number of cells within a range that meet multiple criteria） | Yes |
| COUPDAYBS | 財務 | days from the beginning of the coupon period to the settlement dateの数を返す（Returns the number of days from the beginning of the coupon period to the settlement date） | No |
| COUPDAYS | 財務 | days in the coupon period that contains the settlement dateの数を返す（Returns the number of days in the coupon period that contains the settlement date） | Yes |
| COUPDAYSNC | 財務 | days from the settlement date to the next coupon dateの数を返す（Returns the number of days from the settlement date to the next coupon date） | No |
| COUPNCD | 財務 | next coupon date after the settlement dateを返す（Returns the next coupon date after the settlement date） | No |
| COUPNUM | 財務 | coupons payable between the settlement date and maturity dateの数を返す（Returns the number of coupons payable between the settlement date and maturity date） | No |
| COUPPCD | 財務 | previous coupon date before the settlement dateを返す（Returns the previous coupon date before the settlement date） | No |
| COVAR | 互換性 | covariance, the average of the products of paired deviationsを返す（Returns covariance, the average of the products of paired deviations） | Yes |
| COVARIANCE.P | 統計 | covariance, the average of the products of paired deviationsを返す（Returns covariance, the average of the products of paired deviations） | Yes |
| COVARIANCE.S | 統計 | products deviations for each data point pair in two data setsのsample covariance, the averageを返す（Returns the sample covariance, the average of the products deviations for each data point pair in two data sets） | Yes |
| CRITBINOM | 互換性 | smallest 値 for which the cumulative binomial distribution is less than or equal to a criterion 値を返す（Returns the smallest value for which the cumulative binomial distribution is less than or equal to a criterion value） | Yes |
| CSC | 数学/三角関数 | angleのcosecantを返す（Returns the cosecant of an angle） | Yes |
| CSCH | 数学/三角関数 | angleの双曲線 cosecantを返す（Returns the hyperbolic cosecant of an angle） | Yes |
| CUBEKPIMEMBER | キューブ | key performance indicator (KPI) property and displays the KPI name in the セル. A KPI is a quantifiable measurement, such as monthly gross profit or quarterly employee turnover, that is used to monitor an organization's performanceを返す（Returns a key performance indicator (KPI) property and displays the KPI name in the cell. A KPI is a quantifiable measurement, such as monthly gross profit or quarterly employee turnover, that is used to monitor an organization's performance.） | No |
| CUBEMEMBER | キューブ | member or tuple from the cube. Use to validate that the member or tuple exists in the cubeを返す（Returns a member or tuple from the cube. Use to validate that the member or tuple exists in the cube.） | No |
| CUBEMEMBERPROPERTY | キューブ | member property from the cube. Use to validate that a member name exists within the cube and to return the specified property for this memberの値を返す（Returns the value of a member property from the cube. Use to validate that a member name exists within the cube and to return the specified property for this member.） | No |
| CUBERANKEDMEMBER | キューブ | nth, or ranked, member in a set. Use to return one or more elements in a set, such as the top sales performer or the top 10 studentsを返す（Returns the nth, or ranked, member in a set. Use to return one or more elements in a set, such as the top sales performer or the top 10 students.） | No |
| CUBESET | キューブ | Defines a calculated set of members or tuples by sending a set expression to the cube on the server, which creates the set, and then returns that set to Microsoft Excel（Defines a calculated set of members or tuples by sending a set expression to the cube on the server, which creates the set, and then returns that set to Microsoft Excel.） | No |
| CUBESETCOUNT | キューブ | items in a setの数を返す（Returns the number of items in a set.） | No |
| CUBEVALUE | キューブ | aggregated 値 from the cubeを返す（Returns an aggregated value from the cube.） | No |
| CUMIPMT | 財務 | cumulative interest paid between two periodsを返す（Returns the cumulative interest paid between two periods） | Yes |
| CUMPRINC | 財務 | cumulative principal paid on a loan between two periodsを返す（Returns the cumulative principal paid on a loan between two periods） | Yes |
| DATE | 日付/時刻 | particular dateのserial 数値を返す（Returns the serial number of a particular date） | Yes |
| DATEDIF | 日付/時刻 | 数値 of days, months, or years between two dates. This function is useful in formulas where you need to calculate an ageを計算する（Calculates the number of days, months, or years between two dates. This function is useful in formulas where you need to calculate an age.） | Yes |
| DATEVALUE | 日付/時刻 | date in the form of テキストをserial 数値に変換する（Converts a date in the form of text to a serial number） | Yes |
| DAVERAGE | データベース | selected データベース entriesのaverageを返す（Returns the average of selected database entries） | Yes |
| DAY | 日付/時刻 | serial 数値をday of the monthに変換する（Converts a serial number to a day of the month） | Yes |
| DAYS | 日付/時刻 | days between two datesの数を返す（Returns the number of days between two dates） | Yes |
| DAYS360 | 日付/時刻 | 数値 of days between two dates based on a 360-day yearを計算する（Calculates the number of days between two dates based on a 360-day year） | Yes |
| DB | 財務 | asset for a specified period by using the fixed-declining balance methodの減価償却費を返す（Returns the depreciation of an asset for a specified period by using the fixed-declining balance method） | Yes |
| DBCS | 文字列 | Changes half-width (single-byte) English letters or katakana within a character 文字列 to full-width (double-byte) characters（Changes half-width (single-byte) English letters or katakana within a character string to full-width (double-byte) characters） | No |
| DCOUNT | データベース | セル that contain 数値 in a データベースを数える（Counts the cells that contain numbers in a database） | Yes |
| DCOUNTA | データベース | nonblank セル in a データベースを数える（Counts nonblank cells in a database） | Yes |
| DDB | 財務 | asset for a specified period by using the double-declining balance method or some other method that you specifyの減価償却費を返す（Returns the depreciation of an asset for a specified period by using the double-declining balance method or some other method that you specify） | Yes |
| DEC2BIN | 工学 | decimal 数値をbinaryに変換する（Converts a decimal number to binary） | Yes |
| DEC2HEX | 工学 | decimal 数値をhexadecimalに変換する（Converts a decimal number to hexadecimal） | Yes |
| DEC2OCT | 工学 | decimal 数値をoctalに変換する（Converts a decimal number to octal） | Yes |
| DECIMAL | 数学/三角関数 | テキスト representation of a 数値 in a given base into a decimal 数値を変換する（Converts a text representation of a number in a given base into a decimal number） | Yes |
| DEGREES | 数学/三角関数 | radiansをdegreesに変換する（Converts radians to degrees） | Yes |
| DELTA | 工学 | two 値 are equalかどうかを判定する（Tests whether two values are equal） | Yes |
| DETECTLANGUAGE | 文字列 | Identifies the language of a specified テキスト（Identifies the language of a specified text） | No |
| DEVSQ | 統計 | sum of squares of deviationsを返す（Returns the sum of squares of deviations） | Yes |
| DGET | データベース | Extracts from a データベース a single record that matches the specified criteria（Extracts from a database a single record that matches the specified criteria） | Yes |
| DISC | 財務 | discount rate for a securityを返す（Returns the discount rate for a security） | Yes |
| DMAX | データベース | maximum 値 from selected データベース entriesを返す（Returns the maximum value from selected database entries） | Yes |
| DMIN | データベース | minimum 値 from selected データベース entriesを返す（Returns the minimum value from selected database entries） | Yes |
| DOLLAR | 文字列 | 数値をテキスト, using the $ (dollar) currency formatに変換する（Converts a number to text, using the $ (dollar) currency format） | Yes |
| DOLLARDE | 財務 | dollar price, expressed as a fraction, into a dollar price, expressed as a decimal 数値を変換する（Converts a dollar price, expressed as a fraction, into a dollar price, expressed as a decimal number） | Yes |
| DOLLARFR | 財務 | dollar price, expressed as a decimal 数値, into a dollar price, expressed as a fractionを変換する（Converts a dollar price, expressed as a decimal number, into a dollar price, expressed as a fraction） | Yes |
| DPRODUCT | データベース | Multiplies the 値 in a particular field of records that match the criteria in a データベース（Multiplies the values in a particular field of records that match the criteria in a database） | Yes |
| DROP | 検索/参照 | Excludes a specified 数値 of rows or columns from the start or end of an 配列（Excludes a specified number of rows or columns from the start or end of an array） | No |
| DSTDEV | データベース | Estimates the standard deviation based on a sample of selected データベース entries（Estimates the standard deviation based on a sample of selected database entries） | Yes |
| DSTDEVP | データベース | standard deviation based on the entire population of selected データベース entriesを計算する（Calculates the standard deviation based on the entire population of selected database entries） | Yes |
| DSUM | データベース | Adds the 数値 in the field column of records in the データベース that match the criteria（Adds the numbers in the field column of records in the database that match the criteria） | Yes |
| DURATION | 財務 | security with 定期利息 paymentsのannual durationを返す（Returns the annual duration of a security with periodic interest payments） | No |
| DVAR | データベース | Estimates variance based on a sample from selected データベース entries（Estimates variance based on a sample from selected database entries） | Yes |
| DVARP | データベース | variance based on the entire population of selected データベース entriesを計算する（Calculates variance based on the entire population of selected database entries） | Yes |
| EDATE | 日付/時刻 | serial 数値 of the date that is the indicated 数値 of months before or after the start dateを返す（Returns the serial number of the date that is the indicated number of months before or after the start date） | Yes |
| EFFECT | 財務 | effective annual interest rateを返す（Returns the effective annual interest rate） | Yes |
| ENCODEURL | Web | URL-encoded 文字列を返す（Returns a URL-encoded string） | No |
| EOMONTH | 日付/時刻 | serial 数値 of the last day of the month before or after a specified 数値 of monthsを返す（Returns the serial number of the last day of the month before or after a specified number of months） | Yes |
| ERF | 工学 | error functionを返す（Returns the error function） | Yes |
| ERF.PRECISE | 工学 | error functionを返す（Returns the error function） | No |
| ERFC | 工学 | complementary error functionを返す（Returns the complementary error function） | Yes |
| ERFC.PRECISE | 工学 | complementary ERF function integrated between x and infinityを返す（Returns the complementary ERF function integrated between x and infinity） | No |
| ERROR.TYPE | 情報 | 数値 corresponding to an error typeを返す（Returns a number corresponding to an error type） | Yes |
| EUROCONVERT | User defined functions that are installed with add-ins | 数値 to euros, converts a 数値 from euros to a euro member currency, or converts a 数値 from one euro member currency to another by using the euro as an intermediary (triangulation)を変換する（Converts a number to euros, converts a number from euros to a euro member currency, or converts a number from one euro member currency to another by using the euro as an intermediary (triangulation)） | No |
| EVEN | 数学/三角関数 | 数値 up to the nearest even integerを丸める（Rounds a number up to the nearest even integer） | Yes |
| EXACT | 文字列 | Checks to see if two テキスト 値 are identical（Checks to see if two text values are identical） | Yes |
| EXP | 数学/三角関数 | given 数値のe raised to the powerを返す（Returns e raised to the power of a given number） | Yes |
| EXPAND | 検索/参照 | Expands or pads an 配列 to specified row and column dimensions（Expands or pads an array to specified row and column dimensions） | No |
| EXPON.DIST | 統計 | exponential distributionを返す（Returns the exponential distribution） | Yes |
| EXPONDIST | 互換性 | exponential distributionを返す（Returns the exponential distribution） | Yes |
| F.DIST | 統計 | F 確率 distributionを返す（Returns the F probability distribution） | Yes |
| F.DIST.RT | 統計 | F 確率 distributionを返す（Returns the F probability distribution） | Yes |
| F.INV | 統計 | F 確率 distributionのinverseを返す（Returns the inverse of the F probability distribution） | Yes |
| F.INV.RT | 統計 | F 確率 distributionのinverseを返す（Returns the inverse of the F probability distribution） | Yes |
| F.TEST | 統計 | F-testのresultを返す（Returns the result of an F-test） | Yes |
| FACT | 数学/三角関数 | 数値のfactorialを返す（Returns the factorial of a number） | Yes |
| FACTDOUBLE | 数学/三角関数 | 数値のdouble factorialを返す（Returns the double factorial of a number） | Yes |
| FALSE | 論理 | logical 値 FALSEを返す（Returns the logical value FALSE） | Yes |
| FDIST | 互換性 | F 確率 distributionを返す（Returns the F probability distribution） | Yes |
| FILTER | 検索/参照 | Filters a 範囲 of data based on criteria you define（Filters a range of data based on criteria you define） | No |
| FILTERXML | Web | specific data from the XML content by using the specified XPathを返す（Returns specific data from the XML content by using the specified XPath） | No |
| FIND | 文字列 | one テキスト 値 within another (case-sensitive)を検索する（Finds one text value within another (case-sensitive)） | Yes |
| FINDB | 文字列 | one テキスト 値 within another (case-sensitive)を検索する（Finds one text value within another (case-sensitive)） | No |
| FINV | 互換性 | F 確率 distributionのinverseを返す（Returns the inverse of the F probability distribution） | Yes |
| FISHER | 統計 | Fisher transformationを返す（Returns the Fisher transformation） | Yes |
| FISHERINV | 統計 | Fisher transformationのinverseを返す（Returns the inverse of the Fisher transformation） | Yes |
| FIXED | 文字列 | Formats a 数値 as テキスト with a fixed 数値 of decimals（Formats a number as text with a fixed number of decimals） | Yes |
| FLOOR | 互換性 | 数値 down, toward zeroを丸める（Rounds a number down, toward zero） | Yes |
| FLOOR.MATH | 数学/三角関数 | 数値 down, to the nearest integer or to the nearest multiple of significanceを丸める（Rounds a number down, to the nearest integer or to the nearest multiple of significance） | Yes |
| FLOOR.PRECISE | 数学/三角関数 | 数値 down to the nearest integer or to the nearest multiple of significance. Regardless of the sign of the 数値, the 数値 is rounded downを丸める（Rounds a number down to the nearest integer or to the nearest multiple of significance. Regardless of the sign of the number, the number is rounded down.） | Yes |
| FORECAST | 互換性 | Calculates, or predicts, a future 値 by using existing 値（Calculates, or predicts, a future value by using existing values.） | Yes |
| FORECAST.ETS | 統計 | Exponential Smoothing (ETS) algorithmのfuture 値 based on existing (historical) 値 by using the AAA versionを返す（Returns a future value based on existing (historical) values by using the AAA version of the Exponential Smoothing (ETS) algorithm） | No |
| FORECAST.ETS.CONFINT | 統計 | confidence interval for the forecast 値 at the specified target dateを返す（Returns a confidence interval for the forecast value at the specified target date） | No |
| FORECAST.ETS.SEASONALITY | 統計 | repetitive pattern Excel detects for the specified time seriesのlengthを返す（Returns the length of the repetitive pattern Excel detects for the specified time series） | No |
| FORECAST.ETS.STAT | 統計 | time series forecastingのstatistical 値 as a resultを返す（Returns a statistical value as a result of time series forecasting） | No |
| FORECAST.LINEAR | 統計 | future 値 based on existing 値を返す（Returns a future value based on existing values） | No |
| FORMULATEXT | 検索/参照 | formula at the given reference as テキストを返す（Returns the formula at the given reference as text） | No |
| FREQUENCY | 統計 | frequency distribution as a vertical 配列を返す（Returns a frequency distribution as a vertical array） | Yes |
| FTEST | 互換性 | F-testのresultを返す（Returns the result of an F-test） | Yes |
| FV | 財務 | investmentのfuture 値を返す（Returns the future value of an investment） | Yes |
| FVSCHEDULE | 財務 | future 値 of an initial principal after applying a series of compound interest ratesを返す（Returns the future value of an initial principal after applying a series of compound interest rates） | Yes |
| GAMMA | 統計 | Gamma function 値を返す（Returns the Gamma function value） | Yes |
| GAMMA.DIST | 統計 | gamma distributionを返す（Returns the gamma distribution） | Yes |
| GAMMA.INV | 統計 | gamma cumulative distributionのinverseを返す（Returns the inverse of the gamma cumulative distribution） | Yes |
| GAMMADIST | 互換性 | gamma distributionを返す（Returns the gamma distribution） | Yes |
| GAMMAINV | 互換性 | gamma cumulative distributionのinverseを返す（Returns the inverse of the gamma cumulative distribution） | Yes |
| GAMMALN | 統計 | gamma function, Γ(x)のnatural logarithmを返す（Returns the natural logarithm of the gamma function, Γ(x)） | Yes |
| GAMMALN.PRECISE | 統計 | gamma function, Γ(x)のnatural logarithmを返す（Returns the natural logarithm of the gamma function, Γ(x)） | Yes |
| GAUSS | 統計 | 0.5 less than the standard normal cumulative distributionを返す（Returns 0.5 less than the standard normal cumulative distribution） | Yes |
| GCD | 数学/三角関数 | greatest common divisorを返す（Returns the greatest common divisor） | Yes |
| GEOMEAN | 統計 | geometric meanを返す（Returns the geometric mean） | Yes |
| GESTEP | 工学 | 数値 is greater than a threshold 値かどうかを判定する（Tests whether a number is greater than a threshold value） | Yes |
| GETPIVOTDATA | 検索/参照 | data stored in a PivotTable reportを返す（Returns data stored in a PivotTable report） | No |
| GROUPBY | 検索/参照 | Helps a user group, 集計, sort, and filter data based on the fields you specify（Helps a user group, aggregate, sort, and filter data based on the fields you specify） | No |
| GROWTH | 統計 | 値 along an exponential trendを返す（Returns values along an exponential trend） | Yes |
| HARMEAN | 統計 | harmonic meanを返す（Returns the harmonic mean） | Yes |
| HEX2BIN | 工学 | hexadecimal 数値をbinaryに変換する（Converts a hexadecimal number to binary） | Yes |
| HEX2DEC | 工学 | hexadecimal 数値をdecimalに変換する（Converts a hexadecimal number to decimal） | Yes |
| HEX2OCT | 工学 | hexadecimal 数値をoctalに変換する（Converts a hexadecimal number to octal） | Yes |
| HLOOKUP | 検索/参照 | in the top row of an 配列 and returns the 値 of the indicated セルを検索する（Looks in the top row of an array and returns the value of the indicated cell） | Yes |
| HOUR | 日付/時刻 | serial 数値をhourに変換する（Converts a serial number to an hour） | Yes |
| HSTACK | 検索/参照 | Appends arrays horizontally and in sequence to return a larger 配列（Appends arrays horizontally and in sequence to return a larger array） | No |
| HYPERLINK | 検索/参照 | Creates a shortcut or jump that opens a document stored on a network server, an intranet, or the Internet（Creates a shortcut or jump that opens a document stored on a network server, an intranet, or the Internet） | No |
| HYPGEOM.DIST | 統計 | hypergeometric distributionを返す（Returns the hypergeometric distribution） | Yes |
| HYPGEOMDIST | 互換性 | hypergeometric distributionを返す（Returns the hypergeometric distribution） | Yes |
| IF | 論理 | Specifies a logical test to perform（Specifies a logical test to perform） | Yes |
| IFERROR | 論理 | formulaの値 you specify if a formula evaluates to an error; otherwise, returns the resultを返す（Returns a value you specify if a formula evaluates to an error; otherwise, returns the result of the formula） | Yes |
| IFNA | 論理 | expressionの値 you specify if the expression resolves to #N/A, otherwise returns the resultを返す（Returns the value you specify if the expression resolves to #N/A, otherwise returns the result of the expression） | Yes |
| IFS | 論理 | Checks whether one or more conditions are met and returns a 値 that corresponds to the first TRUE condition（Checks whether one or more conditions are met and returns a value that corresponds to the first TRUE condition.） | Yes |
| IMABS | 工学 | complex 数値の絶対値 (modulus)を返す（Returns the absolute value (modulus) of a complex number） | Yes |
| IMAGE | 検索/参照 | image from a given sourceを返す（Returns an image from a given source） | No |
| IMAGINARY | 工学 | complex 数値のimaginary coefficientを返す（Returns the imaginary coefficient of a complex number） | Yes |
| IMARGUMENT | 工学 | argument theta, an angle expressed in radiansを返す（Returns the argument theta, an angle expressed in radians） | Yes |
| IMCONJUGATE | 工学 | complex 数値のcomplex conjugateを返す（Returns the complex conjugate of a complex number） | Yes |
| IMCOS | 工学 | complex 数値のcosineを返す（Returns the cosine of a complex number） | Yes |
| IMCOSH | 工学 | complex 数値の双曲線 cosineを返す（Returns the hyperbolic cosine of a complex number） | Yes |
| IMCOT | 工学 | complex 数値のcotangentを返す（Returns the cotangent of a complex number） | Yes |
| IMCSC | 工学 | complex 数値のcosecantを返す（Returns the cosecant of a complex number） | Yes |
| IMCSCH | 工学 | complex 数値の双曲線 cosecantを返す（Returns the hyperbolic cosecant of a complex number） | Yes |
| IMDIV | 工学 | two complex 数値のquotientを返す（Returns the quotient of two complex numbers） | Yes |
| IMEXP | 工学 | complex 数値のexponentialを返す（Returns the exponential of a complex number） | Yes |
| IMLN | 工学 | complex 数値のnatural logarithmを返す（Returns the natural logarithm of a complex number） | Yes |
| IMLOG10 | 工学 | complex 数値のbase-10 logarithmを返す（Returns the base-10 logarithm of a complex number） | Yes |
| IMLOG2 | 工学 | complex 数値のbase-2 logarithmを返す（Returns the base-2 logarithm of a complex number） | Yes |
| IMPOWER | 工学 | complex 数値 raised to an integer powerを返す（Returns a complex number raised to an integer power） | Yes |
| IMPRODUCT | 工学 | from 2 to 255 complex 数値のproductを返す（Returns the product of from 2 to 255 complex numbers） | Yes |
| IMREAL | 工学 | complex 数値のreal coefficientを返す（Returns the real coefficient of a complex number） | Yes |
| IMSEC | 工学 | complex 数値のsecantを返す（Returns the secant of a complex number） | Yes |
| IMSECH | 工学 | complex 数値の双曲線 secantを返す（Returns the hyperbolic secant of a complex number） | Yes |
| IMSIN | 工学 | complex 数値のsineを返す（Returns the sine of a complex number） | Yes |
| IMSINH | 工学 | complex 数値の双曲線 sineを返す（Returns the hyperbolic sine of a complex number） | Yes |
| IMSQRT | 工学 | complex 数値のsquare rootを返す（Returns the square root of a complex number） | Yes |
| IMSUB | 工学 | difference between two complex 数値を返す（Returns the difference between two complex numbers） | Yes |
| IMSUM | 工学 | complex 数値のsumを返す（Returns the sum of complex numbers） | Yes |
| IMTAN | 工学 | complex 数値のtangentを返す（Returns the tangent of a complex number） | Yes |
| INDEX | 検索/参照 | Uses an index to choose a 値 from a reference or 配列（Uses an index to choose a value from a reference or array） | Yes |
| INDIRECT | 検索/参照 | reference indicated by a テキスト 値を返す（Returns a reference indicated by a text value） | No |
| INFO | 情報 | information about the current operating environment Note: This function is not available in Excel for the webを返す（Returns information about the current operating environment Note: This function is not available in Excel for the web.） | No |
| INT | 数学/三角関数 | 数値 down to the nearest integerを丸める（Rounds a number down to the nearest integer） | Yes |
| INTERCEPT | 統計 | linear regression lineのinterceptを返す（Returns the intercept of the linear regression line） | Yes |
| INTRATE | 財務 | interest rate for a fully invested securityを返す（Returns the interest rate for a fully invested security） | No |
| IPMT | 財務 | interest payment for an investment for a given periodを返す（Returns the interest payment for an investment for a given period） | Yes |
| IRR | 財務 | internal rate of return for a series of cash flowsを返す（Returns the internal rate of return for a series of cash flows） | Yes |
| ISBLANK | 情報 | the 値 is blankなら TRUE を返す（Returns TRUE if the value is blank） | Yes |
| ISERR | 情報 | the 値 is any error 値 except #N/Aなら TRUE を返す（Returns TRUE if the value is any error value except #N/A） | Yes |
| ISERROR | 情報 | the 値 is any error 値なら TRUE を返す（Returns TRUE if the value is any error value） | Yes |
| ISEVEN | 情報 | the 数値 is evenなら TRUE を返す（Returns TRUE if the number is even） | Yes |
| ISFORMULA | 情報 | there is a reference to a セル that contains a formulaなら TRUE を返す（Returns TRUE if there is a reference to a cell that contains a formula） | No |
| ISLOGICAL | 情報 | the 値 is a logical 値なら TRUE を返す（Returns TRUE if the value is a logical value） | Yes |
| ISNA | 情報 | the 値 is the #N/A error 値なら TRUE を返す（Returns TRUE if the value is the #N/A error value） | Yes |
| ISNONTEXT | 情報 | the 値 is not テキストなら TRUE を返す（Returns TRUE if the value is not text） | Yes |
| ISNUMBER | 情報 | the 値 is a 数値なら TRUE を返す（Returns TRUE if the value is a number） | Yes |
| ISO.CEILING | 数学/三角関数 | significanceの数値 that is rounded up to the nearest integer or to the nearest multipleを返す（Returns a number that is rounded up to the nearest integer or to the nearest multiple of significance） | Yes |
| ISODD | 情報 | the 数値 is oddなら TRUE を返す（Returns TRUE if the number is odd） | Yes |
| ISOMITTED | 情報 | Checks whether the 値 in a LAMBDA is missing and returns TRUE or FALSE（Checks whether the value in a LAMBDA is missing and returns TRUE or FALSE） | No |
| ISOWEEKNUM | 日付/時刻 | the ISO week 数値 of the year for a given dateの数を返す（Returns the number of the ISO week number of the year for a given date） | Yes |
| ISPMT | 財務 | interest paid during a specific period of an investmentを計算する（Calculates the interest paid during a specific period of an investment） | Yes |
| ISREF | 情報 | the 値 is a referenceなら TRUE を返す（Returns TRUE if the value is a reference） | No |
| ISTEXT | 情報 | the 値 is テキストなら TRUE を返す（Returns TRUE if the value is text） | Yes |
| KURT | 統計 | data setのkurtosisを返す（Returns the kurtosis of a data set） | Yes |
| LAMBDA | 論理 | Create custom, reusable functions and call them by a friendly name（Create custom, reusable functions and call them by a friendly name） | No |
| LARGE | 統計 | k-th largest 値 in a data setを返す（Returns the k-th largest value in a data set） | Yes |
| LCM | 数学/三角関数 | least common multipleを返す（Returns the least common multiple） | Yes |
| LEFT | 文字列 | leftmost characters from a テキスト 値を返す（Returns the leftmost characters from a text value） | Yes |
| LEFTB | 文字列 | leftmost characters from a テキスト 値を返す（Returns the leftmost characters from a text value） | No |
| LEN | 文字列 | characters in a テキスト 文字列の数を返す（Returns the number of characters in a text string） | Yes |
| LENB | 文字列 | characters in a テキスト 文字列の数を返す（Returns the number of characters in a text string） | No |
| LET | 論理 | Assigns names to calculation results（Assigns names to calculation results） | No |
| LINEST | 統計 | linear trendのparametersを返す（Returns the parameters of a linear trend） | Yes |
| LN | 数学/三角関数 | 数値のnatural logarithmを返す（Returns the natural logarithm of a number） | Yes |
| LOG | 数学/三角関数 | 数値 to a specified baseのlogarithmを返す（Returns the logarithm of a number to a specified base） | Yes |
| LOG10 | 数学/三角関数 | 数値のbase-10 logarithmを返す（Returns the base-10 logarithm of a number） | Yes |
| LOGEST | 統計 | exponential trendのparametersを返す（Returns the parameters of an exponential trend） | Yes |
| LOGINV | 互換性 | lognormal cumulative distribution functionのinverseを返す（Returns the inverse of the lognormal cumulative distribution function） | Yes |
| LOGNORM.DIST | 統計 | cumulative lognormal distributionを返す（Returns the cumulative lognormal distribution） | Yes |
| LOGNORM.INV | 統計 | lognormal cumulative distributionのinverseを返す（Returns the inverse of the lognormal cumulative distribution） | Yes |
| LOGNORMDIST | 互換性 | cumulative lognormal distributionを返す（Returns the cumulative lognormal distribution） | Yes |
| LOOKUP | 検索/参照 | up 値 in a vector or 配列を検索する（Looks up values in a vector or array） | Yes |
| LOWER | 文字列 | テキストをlowercaseに変換する（Converts text to lowercase） | Yes |
| MAKEARRAY | 論理 | specified row and column size, by applying a LAMBDAのcalculated 配列を返す（Returns a calculated array of a specified row and column size, by applying a LAMBDA） | No |
| MAP | 論理 | 配列 formed by mapping each 値 in the 配列(s) to a new 値 by applying a LAMBDA to create a new 値を返す（Returns an array formed by mapping each value in the array(s) to a new value by applying a LAMBDA to create a new value） | No |
| MATCH | 検索/参照 | up 値 in a reference or 配列を検索する（Looks up values in a reference or array） | Yes |
| MAX | 統計 | argumentsのmaximum 値 in a リストを返す（Returns the maximum value in a list of arguments） | Yes |
| MAXA | 統計 | arguments, including 数値, テキスト, and logical 値のmaximum 値 in a リストを返す（Returns the maximum value in a list of arguments, including numbers, text, and logical values） | Yes |
| MAXIFS | 統計 | conditions or criteriaのmaximum 値 among セル specified by a given setを返す（Returns the maximum value among cells specified by a given set of conditions or criteria） | Yes |
| MDETERM | 数学/三角関数 | 配列のmatrix determinantを返す（Returns the matrix determinant of an array） | No |
| MDURATION | 財務 | $100のMacauley modified duration for a security with an assumed par 値を返す（Returns the Macauley modified duration for a security with an assumed par value of $100） | No |
| MEDIAN | 統計 | given 数値のmedianを返す（Returns the median of the given numbers） | Yes |
| MID | 文字列 | characters from a テキスト 文字列 starting at the position you specifyのspecific 数値を返す（Returns a specific number of characters from a text string starting at the position you specify） | Yes |
| MIDB | 文字列 | characters from a テキスト 文字列 starting at the position you specifyのspecific 数値を返す（Returns a specific number of characters from a text string starting at the position you specify） | No |
| MIN | 統計 | argumentsのminimum 値 in a リストを返す（Returns the minimum value in a list of arguments） | Yes |
| MINA | 統計 | arguments, including 数値, テキスト, and logical 値のsmallest 値 in a リストを返す（Returns the smallest value in a list of arguments, including numbers, text, and logical values） | Yes |
| MINIFS | 統計 | conditions or criteriaのminimum 値 among セル specified by a given setを返す（Returns the minimum value among cells specified by a given set of conditions or criteria.） | Yes |
| MINUTE | 日付/時刻 | serial 数値をminuteに変換する（Converts a serial number to a minute） | Yes |
| MINVERSE | 数学/三角関数 | 配列のmatrix inverseを返す（Returns the matrix inverse of an array） | No |
| MIRR | 財務 | return where positive and negative cash flows are financed at different ratesのinternal rateを返す（Returns the internal rate of return where positive and negative cash flows are financed at different rates） | Yes |
| MMULT | 数学/三角関数 | two arraysのmatrix productを返す（Returns the matrix product of two arrays） | Yes |
| MOD | 数学/三角関数 | remainder from divisionを返す（Returns the remainder from division） | Yes |
| MODE | 互換性 | most common 値 in a data setを返す（Returns the most common value in a data set） | No |
| MODE.MULT | 統計 | vertical 配列 of the most frequently occurring, or repetitive 値 in an 配列 or 範囲 of dataを返す（Returns a vertical array of the most frequently occurring, or repetitive values in an array or range of data） | Yes |
| MODE.SNGL | 統計 | most common 値 in a data setを返す（Returns the most common value in a data set） | Yes |
| MONTH | 日付/時刻 | serial 数値をmonthに変換する（Converts a serial number to a month） | Yes |
| MROUND | 数学/三角関数 | 数値 rounded to the desired multipleを返す（Returns a number rounded to the desired multiple） | Yes |
| MULTINOMIAL | 数学/三角関数 | multinomial of a set of 数値を返す（Returns the multinomial of a set of numbers） | Yes |
| MUNIT | 数学/三角関数 | unit matrix or the specified dimensionを返す（Returns the unit matrix or the specified dimension） | Yes |
| N | 情報 | 値 converted to a 数値を返す（Returns a value converted to a number） | Yes |
| NA | 情報 | error 値 #N/Aを返す（Returns the error value #N/A） | Yes |
| NEGBINOM.DIST | 統計 | negative binomial distributionを返す（Returns the negative binomial distribution） | Yes |
| NEGBINOMDIST | 互換性 | negative binomial distributionを返す（Returns the negative binomial distribution） | Yes |
| NETWORKDAYS | 日付/時刻 | whole workdays between two datesの数を返す（Returns the number of whole workdays between two dates） | Yes |
| NETWORKDAYS.INTL | 日付/時刻 | whole workdays between two dates using parameters to indicate which and how many days are weekend daysの数を返す（Returns the number of whole workdays between two dates using parameters to indicate which and how many days are weekend days） | Yes |
| NOMINAL | 財務 | annual nominal interest rateを返す（Returns the annual nominal interest rate） | Yes |
| NORM.DIST | 統計 | normal cumulative distributionを返す（Returns the normal cumulative distribution） | Yes |
| NORM.INV | 統計 | normal cumulative distributionのinverseを返す（Returns the inverse of the normal cumulative distribution） | Yes |
| NORM.S.DIST | 統計 | standard normal cumulative distributionを返す（Returns the standard normal cumulative distribution） | Yes |
| NORM.S.INV | 統計 | standard normal cumulative distributionのinverseを返す（Returns the inverse of the standard normal cumulative distribution） | Yes |
| NORMDIST | 互換性 | normal cumulative distributionを返す（Returns the normal cumulative distribution） | Yes |
| NORMINV | 互換性 | normal cumulative distributionのinverseを返す（Returns the inverse of the normal cumulative distribution） | Yes |
| NORMSDIST | 互換性 | standard normal cumulative distributionを返す（Returns the standard normal cumulative distribution） | Yes |
| NORMSINV | 互換性 | standard normal cumulative distributionのinverseを返す（Returns the inverse of the standard normal cumulative distribution） | Yes |
| NOT | 論理 | Reverses the logic of its argument（Reverses the logic of its argument） | Yes |
| NOW | 日付/時刻 | current date and timeのserial 数値を返す（Returns the serial number of the current date and time） | Yes |
| NPER | 財務 | periods for an investmentの数を返す（Returns the number of periods for an investment） | Yes |
| NPV | 財務 | net present 値 of an investment based on a series of periodic cash flows and a discount rateを返す（Returns the net present value of an investment based on a series of periodic cash flows and a discount rate） | Yes |
| NUMBERVALUE | 文字列 | テキストを数値 in a locale-independent mannerに変換する（Converts text to number in a locale-independent manner） | Yes |
| OCT2BIN | 工学 | octal 数値をbinaryに変換する（Converts an octal number to binary） | Yes |
| OCT2DEC | 工学 | octal 数値をdecimalに変換する（Converts an octal number to decimal） | Yes |
| OCT2HEX | 工学 | octal 数値をhexadecimalに変換する（Converts an octal number to hexadecimal） | Yes |
| ODD | 数学/三角関数 | 数値 up to the nearest odd integerを丸める（Rounds a number up to the nearest odd integer） | Yes |
| ODDFPRICE | 財務 | security with an odd first periodのprice per $100 face 値を返す（Returns the price per $100 face value of a security with an odd first period） | No |
| ODDFYIELD | 財務 | security with an odd first periodのyieldを返す（Returns the yield of a security with an odd first period） | No |
| ODDLPRICE | 財務 | security with an odd last periodのprice per $100 face 値を返す（Returns the price per $100 face value of a security with an odd last period） | No |
| ODDLYIELD | 財務 | security with an odd last periodのyieldを返す（Returns the yield of a security with an odd last period） | No |
| OFFSET | 検索/参照 | reference offset from a given referenceを返す（Returns a reference offset from a given reference） | No |
| OR | 論理 | any argument is TRUEなら TRUE を返す（Returns TRUE if any argument is TRUE） | Yes |
| PDURATION | 財務 | periods required by an investment to reach a specified 値の数を返す（Returns the number of periods required by an investment to reach a specified value） | Yes |
| PEARSON | 統計 | Pearson product moment correlation coefficientを返す（Returns the Pearson product moment correlation coefficient） | Yes |
| PERCENTILE | 互換性 | 値 in a 範囲のk-th percentileを返す（Returns the k-th percentile of values in a range） | No |
| PERCENTILE.EXC | 統計 | 値 in a 範囲, where k is in the 範囲 0..1, exclusiveのk-th percentileを返す（Returns the k-th percentile of values in a range, where k is in the range 0..1, exclusive） | Yes |
| PERCENTILE.INC | 統計 | 値 in a 範囲のk-th percentileを返す（Returns the k-th percentile of values in a range） | Yes |
| PERCENTOF | 数学/三角関数 | Sums the 値 in the subset and divides it by all the 値（Sums the values in the subset and divides it by all the values） | No |
| PERCENTRANK | 互換性 | 値 in a data setのpercentage rankを返す（Returns the percentage rank of a value in a data set） | No |
| PERCENTRANK.EXC | 統計 | rank of a 値 in a data set as a percentage (0..1, exclusive) of the data setを返す（Returns the rank of a value in a data set as a percentage (0..1, exclusive) of the data set） | Yes |
| PERCENTRANK.INC | 統計 | 値 in a data setのpercentage rankを返す（Returns the percentage rank of a value in a data set） | Yes |
| PERMUT | 統計 | permutations for a given 数値 of objectsの数を返す（Returns the number of permutations for a given number of objects） | Yes |
| PERMUTATIONA | 統計 | permutations for a given 数値 of objects (with repetitions) that can be selected from the total objectsの数を返す（Returns the number of permutations for a given number of objects (with repetitions) that can be selected from the total objects） | Yes |
| PHI | 統計 | density function for a standard normal distributionの値を返す（Returns the value of the density function for a standard normal distribution） | Yes |
| PHONETIC | 文字列 | Extracts the phonetic (furigana) characters from a テキスト 文字列（Extracts the phonetic (furigana) characters from a text string） | No |
| PI | 数学/三角関数 | piの値を返す（Returns the value of pi） | Yes |
| PIVOTBY | 検索/参照 | Helps a user group, 集計, sort, and filter data based on the row and column fields that you specify（Helps a user group, aggregate, sort, and filter data based on the row and column fields that you specify） | No |
| PMT | 財務 | periodic payment for an annuityを返す（Returns the periodic payment for an annuity） | Yes |
| POISSON | 互換性 | Poisson distributionを返す（Returns the Poisson distribution） | No |
| POISSON.DIST | 統計 | Poisson distributionを返す（Returns the Poisson distribution） | Yes |
| POWER | 数学/三角関数 | 数値 raised to a powerのresultを返す（Returns the result of a number raised to a power） | Yes |
| PPMT | 財務 | payment on the principal for an investment for a given periodを返す（Returns the payment on the principal for an investment for a given period） | Yes |
| PRICE | 財務 | 定期利息を支払う証券のprice per $100 face 値を返す（Returns the price per $100 face value of a security that pays periodic interest） | No |
| PRICEDISC | 財務 | discounted securityのprice per $100 face 値を返す（Returns the price per $100 face value of a discounted security） | Yes |
| PRICEMAT | 財務 | 満期時に利息を支払う証券のprice per $100 face 値を返す（Returns the price per $100 face value of a security that pays interest at maturity） | No |
| PROB | 統計 | 確率 that 値 in a 範囲 are between two limitsを返す（Returns the probability that values in a range are between two limits） | Yes |
| PRODUCT | 数学/三角関数 | Multiplies its arguments（Multiplies its arguments） | Yes |
| PROPER | 文字列 | Capitalizes the first letter in each word of a テキスト 値（Capitalizes the first letter in each word of a text value） | Yes |
| PV | 財務 | investmentのpresent 値を返す（Returns the present value of an investment） | Yes |
| QUARTILE | 互換性 | data setのquartileを返す（Returns the quartile of a data set） | No |
| QUARTILE.EXC | 統計 | data set, based on percentile 値 from 0..1, exclusiveのquartileを返す（Returns the quartile of the data set, based on percentile values from 0..1, exclusive） | Yes |
| QUARTILE.INC | 統計 | data setのquartileを返す（Returns the quartile of a data set） | Yes |
| QUOTIENT | 数学/三角関数 | divisionのinteger portionを返す（Returns the integer portion of a division） | Yes |
| RADIANS | 数学/三角関数 | degreesをradiansに変換する（Converts degrees to radians） | Yes |
| RAND | 数学/三角関数 | random 数値 between 0 and 1を返す（Returns a random number between 0 and 1） | Yes |
| RANDARRAY | 数学/三角関数 | 配列 of random 数値 between 0 and 1. However, you can specify the 数値 of rows and columns to fill, minimum and maximum 値, and whether to return whole 数値 or decimal 値を返す（Returns an array of random numbers between 0 and 1. However, you can specify the number of rows and columns to fill, minimum and maximum values, and whether to return whole numbers or decimal values.） | No |
| RANDBETWEEN | 数学/三角関数 | random 数値 between the 数値 you specifyを返す（Returns a random number between the numbers you specify） | Yes |
| RANK | 互換性 | rank of a 数値 in a リスト of 数値を返す（Returns the rank of a number in a list of numbers） | No |
| RANK.AVG | 統計 | rank of a 数値 in a リスト of 数値を返す（Returns the rank of a number in a list of numbers） | Yes |
| RANK.EQ | 統計 | rank of a 数値 in a リスト of 数値を返す（Returns the rank of a number in a list of numbers） | Yes |
| RATE | 財務 | annuityのinterest rate per periodを返す（Returns the interest rate per period of an annuity） | Yes |
| RECEIVED | 財務 | amount received at maturity for a fully invested securityを返す（Returns the amount received at maturity for a fully invested security） | No |
| REDUCE | 論理 | Reduces an 配列 to an accumulated 値 by applying a LAMBDA to each 値 and returning the total 値 in the accumulator（Reduces an array to an accumulated value by applying a LAMBDA to each value and returning the total value in the accumulator） | No |
| REGEXEXTRACT | 文字列 | Extracts strings within the provided テキスト that matches the pattern（Extracts strings within the provided text that matches the pattern） | No |
| REGEXREPLACE | 文字列 | Replaces strings within the provided テキスト that matches the pattern with replacement（Replaces strings within the provided text that matches the pattern with replacement） | No |
| REGEXTEST | 文字列 | Determines whether any part of テキスト matches the pattern（Determines whether any part of text matches the pattern） | No |
| REGISTER.ID | User defined functions that are installed with add-ins | specified dynamic link library (DLL) or code resource that has been previously registeredのregister IDを返す（Returns the register ID of the specified dynamic link library (DLL) or code resource that has been previously registered） | No |
| REPLACE | 文字列 | Replaces characters within テキスト（Replaces characters within text） | Yes |
| REPLACEB | 文字列 | Replaces characters within テキスト（Replaces characters within text） | No |
| REPT | 文字列 | Repeats テキスト a given 数値 of times（Repeats text a given number of times） | Yes |
| RIGHT | 文字列 | rightmost characters from a テキスト 値を返す（Returns the rightmost characters from a text value） | Yes |
| RIGHTB | 文字列 | rightmost characters from a テキスト 値を返す（Returns the rightmost characters from a text value） | No |
| ROMAN | 数学/三角関数 | アラビア数字 numeralをRoman, as テキストに変換する（Converts an Arabic numeral to Roman, as text） | Yes |
| ROUND | 数学/三角関数 | 数値 to a specified 数値 of digitsを丸める（Rounds a number to a specified number of digits） | Yes |
| ROUNDDOWN | 数学/三角関数 | 数値 down, toward zeroを丸める（Rounds a number down, toward zero） | Yes |
| ROUNDUP | 数学/三角関数 | 数値 up, away from zeroを丸める（Rounds a number up, away from zero） | Yes |
| ROW | 検索/参照 | referenceのrow 数値を返す（Returns the row number of a reference） | Yes |
| ROWS | 検索/参照 | rows in a referenceの数を返す（Returns the number of rows in a reference） | Yes |
| RRI | 財務 | investmentのequivalent interest rate for the growthを返す（Returns an equivalent interest rate for the growth of an investment） | Yes |
| RSQ | 統計 | Pearson product moment correlation coefficientのsquareを返す（Returns the square of the Pearson product moment correlation coefficient） | Yes |
| RTD | 検索/参照 | Retrieves real-time data from a program that supports COM automation（Retrieves real-time data from a program that supports COM automation） | No |
| SCAN | 論理 | Scans an 配列 by applying a LAMBDA to each 値 and returns an 配列 that has each intermediate 値（Scans an array by applying a LAMBDA to each value and returns an array that has each intermediate value） | No |
| SEARCH | 文字列 | one テキスト 値 within another (not case-sensitive)を検索する（Finds one text value within another (not case-sensitive)） | Yes |
| SEARCHB | 文字列 | one テキスト 値 within another (not case-sensitive)を検索する（Finds one text value within another (not case-sensitive)） | No |
| SEC | 数学/三角関数 | angleのsecantを返す（Returns the secant of an angle） | Yes |
| SECH | 数学/三角関数 | angleの双曲線 secantを返す（Returns the hyperbolic secant of an angle） | Yes |
| SECOND | 日付/時刻 | serial 数値をsecondに変換する（Converts a serial number to a second） | Yes |
| SEQUENCE | 数学/三角関数 | Generates a リスト of sequential 数値 in an 配列, such as 1, 2, 3, 4（Generates a list of sequential numbers in an array, such as 1, 2, 3, 4） | No |
| SERIESSUM | 数学/三角関数 | power series based on the formulaのsumを返す（Returns the sum of a power series based on the formula） | Yes |
| SHEET | 情報 | referenced sheetのsheet 数値を返す（Returns the sheet number of the referenced sheet） | No |
| SHEETS | 情報 | sheets in a referenceの数を返す（Returns the number of sheets in a reference） | No |
| SIGN | 数学/三角関数 | 数値のsignを返す（Returns the sign of a number） | Yes |
| SIN | 数学/三角関数 | given angleのsineを返す（Returns the sine of the given angle） | Yes |
| SINH | 数学/三角関数 | 数値の双曲線 sineを返す（Returns the hyperbolic sine of a number） | Yes |
| SKEW | 統計 | distributionのskewnessを返す（Returns the skewness of a distribution） | Yes |
| SKEW.P | 統計 | skewness of a distribution based on a population: a characterization of the degree of asymmetry of a distribution around its meanを返す（Returns the skewness of a distribution based on a population: a characterization of the degree of asymmetry of a distribution around its mean） | Yes |
| SLN | 財務 | asset for one periodのstraight-line 減価償却費を返す（Returns the straight-line depreciation of an asset for one period） | Yes |
| SLOPE | 統計 | linear regression lineのslopeを返す（Returns the slope of the linear regression line） | Yes |
| SMALL | 統計 | k-th smallest 値 in a data setを返す（Returns the k-th smallest value in a data set） | Yes |
| SORT | 検索/参照 | Sorts the contents of a 範囲 or 配列（Sorts the contents of a range or array） | Yes |
| SORTBY | 検索/参照 | Sorts the contents of a 範囲 or 配列 based on the 値 in a corresponding 範囲 or 配列（Sorts the contents of a range or array based on the values in a corresponding range or array） | No |
| SQRT | 数学/三角関数 | positive square rootを返す（Returns a positive square root） | Yes |
| SQRTPI | 数学/三角関数 | (数値 * pi)のsquare rootを返す（Returns the square root of (number * pi)） | Yes |
| STANDARDIZE | 統計 | normalized 値を返す（Returns a normalized value） | Yes |
| STDEV | 互換性 | Estimates standard deviation based on a sample（Estimates standard deviation based on a sample） | No |
| STDEV.P | 統計 | standard deviation based on the entire populationを計算する（Calculates standard deviation based on the entire population） | Yes |
| STDEV.S | 統計 | Estimates standard deviation based on a sample（Estimates standard deviation based on a sample） | Yes |
| STDEVA | 統計 | Estimates standard deviation based on a sample, including 数値, テキスト, and logical 値（Estimates standard deviation based on a sample, including numbers, text, and logical values） | Yes |
| STDEVP | 互換性 | standard deviation based on the entire populationを計算する（Calculates standard deviation based on the entire population） | Yes |
| STDEVPA | 統計 | standard deviation based on the entire population, including 数値, テキスト, and logical 値を計算する（Calculates standard deviation based on the entire population, including numbers, text, and logical values） | Yes |
| STEYX | 統計 | predicted y-値 for each x in the regressionのstandard errorを返す（Returns the standard error of the predicted y-value for each x in the regression） | Yes |
| STOCKHISTORY | 情報 | Retrieves historical data about a financial instrument（Retrieves historical data about a financial instrument） | No |
| SUBSTITUTE | 文字列 | Substitutes new テキスト for old テキスト in a テキスト 文字列（Substitutes new text for old text in a text string） | Yes |
| SUBTOTAL | 数学/三角関数 | subtotal in a リスト or データベースを返す（Returns a subtotal in a list or database） | Yes |
| SUM | 数学/三角関数 | Adds its arguments（Adds its arguments） | Yes |
| SUMIF | 数学/三角関数 | Adds the セル specified by a given criteria（Adds the cells specified by a given criteria） | Yes |
| SUMIFS | 数学/三角関数 | Adds the セル in a 範囲 that meet multiple criteria（Adds the cells in a range that meet multiple criteria） | Yes |
| SUMPRODUCT | 数学/三角関数 | sum of the products of corresponding 配列 componentsを返す（Returns the sum of the products of corresponding array components） | Yes |
| SUMSQ | 数学/三角関数 | sum of the squares of the argumentsを返す（Returns the sum of the squares of the arguments） | Yes |
| SUMX2MY2 | 数学/三角関数 | sum of the difference of squares of corresponding 値 in two arraysを返す（Returns the sum of the difference of squares of corresponding values in two arrays） | Yes |
| SUMX2PY2 | 数学/三角関数 | sum of the sum of squares of corresponding 値 in two arraysを返す（Returns the sum of the sum of squares of corresponding values in two arrays） | Yes |
| SUMXMY2 | 数学/三角関数 | sum of squares of differences of corresponding 値 in two arraysを返す（Returns the sum of squares of differences of corresponding values in two arrays） | Yes |
| SWITCH | 論理 | Evaluates an expression against a リスト of 値 and returns the result corresponding to the first matching 値. If there is no match, an optional default 値 may be returned（Evaluates an expression against a list of values and returns the result corresponding to the first matching value. If there is no match, an optional default value may be returned.） | Yes |
| SYD | 財務 | asset for a specified periodのsum-of-years' digits 減価償却費を返す（Returns the sum-of-years' digits depreciation of an asset for a specified period） | Yes |
| T | 文字列 | its argumentsをテキストに変換する（Converts its arguments to text） | Yes |
| T.DIST | 統計 | Percentage Points (確率) for the Student t-distributionを返す（Returns the Percentage Points (probability) for the Student t-distribution） | Yes |
| T.DIST.2T | 統計 | Percentage Points (確率) for the Student t-distributionを返す（Returns the Percentage Points (probability) for the Student t-distribution） | Yes |
| T.DIST.RT | 統計 | Student's t-distributionを返す（Returns the Student's t-distribution） | Yes |
| T.INV | 統計 | t-値 of the Student's t-distribution as a function of the 確率 and the degrees of freedomを返す（Returns the t-value of the Student's t-distribution as a function of the probability and the degrees of freedom） | Yes |
| T.INV.2T | 統計 | Student's t-distributionのinverseを返す（Returns the inverse of the Student's t-distribution） | Yes |
| T.TEST | 統計 | 確率 associated with a Student's t-testを返す（Returns the probability associated with a Student's t-test） | Yes |
| TAKE | 検索/参照 | specified 数値 of contiguous rows or columns from the start or end of an 配列を返す（Returns a specified number of contiguous rows or columns from the start or end of an array） | No |
| TAN | 数学/三角関数 | 数値のtangentを返す（Returns the tangent of a number） | Yes |
| TANH | 数学/三角関数 | 数値の双曲線 tangentを返す（Returns the hyperbolic tangent of a number） | Yes |
| TBILLEQ | 財務 | bond-equivalent yield for a Treasury billを返す（Returns the bond-equivalent yield for a Treasury bill） | Yes |
| TBILLPRICE | 財務 | price per $100 face 値 for a Treasury billを返す（Returns the price per $100 face value for a Treasury bill） | Yes |
| TBILLYIELD | 財務 | yield for a Treasury billを返す（Returns the yield for a Treasury bill） | Yes |
| TDIST | 互換性 | Student's t-distributionを返す（Returns the Student's t-distribution） | Yes |
| TEXT | 文字列 | Formats a 数値 and converts it to テキスト（Formats a number and converts it to text） | Yes |
| TEXTAFTER | 文字列 | テキスト that occurs after given character or 文字列を返す（Returns text that occurs after given character or string） | No |
| TEXTBEFORE | 文字列 | テキスト that occurs before a given character or 文字列を返す（Returns text that occurs before a given character or string） | No |
| TEXTJOIN | 文字列 | テキスト: Combines the テキスト from multiple 範囲 and/or strings（Text: Combines the text from multiple ranges and/or strings） | Yes |
| TEXTSPLIT | 文字列 | Splits テキスト strings by using column and row delimiters（Splits text strings by using column and row delimiters） | No |
| TIME | 日付/時刻 | particular timeのserial 数値を返す（Returns the serial number of a particular time） | Yes |
| TIMEVALUE | 日付/時刻 | time in the form of テキストをserial 数値に変換する（Converts a time in the form of text to a serial number） | Yes |
| TINV | 互換性 | Student's t-distributionのinverseを返す（Returns the inverse of the Student's t-distribution） | Yes |
| TOCOL | 検索/参照 | 配列 in a single columnを返す（Returns the array in a single column） | No |
| TODAY | 日付/時刻 | today's dateのserial 数値を返す（Returns the serial number of today's date） | Yes |
| TOROW | 検索/参照 | 配列 in a single rowを返す（Returns the array in a single row） | No |
| TRANSLATE | 文字列 | Translates a テキスト from one language to another（Translates a text from one language to another） | No |
| TRANSPOSE | 検索/参照 | 配列のtransposeを返す（Returns the transpose of an array） | Yes |
| TREND | 統計 | 値 along a linear trendを返す（Returns values along a linear trend） | Yes |
| TRIM | 文字列 | Removes spaces from テキスト（Removes spaces from text） | Yes |
| TRIMMEAN | 統計 | mean of the interior of a data setを返す（Returns the mean of the interior of a data set） | Yes |
| TRIMRANGE | 検索/参照 | Scans in from the edges of a 範囲 or 配列 until it finds a non-blank セル (or 値), it then excludes those blank rows or columns（Scans in from the edges of a range or array until it finds a non-blank cell (or value), it then excludes those blank rows or columns） | No |
| TRUE | 論理 | logical 値 TRUEを返す（Returns the logical value TRUE） | Yes |
| TRUNC | 数学/三角関数 | 数値 to an integerを切り捨てる（Truncates a number to an integer） | Yes |
| TTEST | 互換性 | 確率 associated with a Student's t-testを返す（Returns the probability associated with a Student's t-test） | Yes |
| TYPE | 情報 | 値の数値 indicating the data typeを返す（Returns a number indicating the data type of a value） | Yes |
| UNICHAR | 文字列 | Unicode character that is references by the given numeric 値を返す（Returns the Unicode character that is references by the given numeric value） | Yes |
| UNICODE | 文字列 | テキストの数値 (code point) that corresponds to the first characterを返す（Returns the number (code point) that corresponds to the first character of the text） | Yes |
| UNIQUE | 検索/参照 | unique 値 in a リスト or 範囲のリストを返す（Returns a list of unique values in a list or range） | Yes |
| UPPER | 文字列 | テキストをuppercaseに変換する（Converts text to uppercase） | Yes |
| VALUE | 文字列 | テキスト argumentを数値に変換する（Converts a text argument to a number） | Yes |
| VALUETOTEXT | 文字列 | テキスト from any specified 値を返す（Returns text from any specified value） | No |
| VAR | 互換性 | Estimates variance based on a sample（Estimates variance based on a sample） | No |
| VAR.P | 統計 | variance based on the entire populationを計算する（Calculates variance based on the entire population） | Yes |
| VAR.S | 統計 | Estimates variance based on a sample（Estimates variance based on a sample） | Yes |
| VARA | 統計 | Estimates variance based on a sample, including 数値, テキスト, and logical 値（Estimates variance based on a sample, including numbers, text, and logical values） | Yes |
| VARP | 互換性 | variance based on the entire populationを計算する（Calculates variance based on the entire population） | Yes |
| VARPA | 統計 | variance based on the entire population, including 数値, テキスト, and logical 値を計算する（Calculates variance based on the entire population, including numbers, text, and logical values） | Yes |
| VDB | 財務 | asset for a specified or partial period by using a declining balance methodの減価償却費を返す（Returns the depreciation of an asset for a specified or partial period by using a declining balance method） | No |
| VLOOKUP | 検索/参照 | in the first column of an 配列 and moves across the row to return the 値 of a セルを検索する（Looks in the first column of an array and moves across the row to return the value of a cell） | Yes |
| VSTACK | 検索/参照 | Appends arrays vertically and in sequence to return a larger 配列（Appends arrays vertically and in sequence to return a larger array） | No |
| WEBSERVICE | Web | data from a web serviceを返す（Returns data from a web service） | No |
| WEEKDAY | 日付/時刻 | serial 数値をday of the weekに変換する（Converts a serial number to a day of the week） | Yes |
| WEEKNUM | 日付/時刻 | serial 数値を数値 representing where the week falls numerically with a yearに変換する（Converts a serial number to a number representing where the week falls numerically with a year） | Yes |
| WEIBULL | 互換性 | Weibull distributionを返す（Returns the Weibull distribution） | No |
| WEIBULL.DIST | 統計 | Weibull distributionを返す（Returns the Weibull distribution） | Yes |
| WORKDAY | 日付/時刻 | serial 数値 of the date before or after a specified 数値 of workdaysを返す（Returns the serial number of the date before or after a specified number of workdays） | Yes |
| WORKDAY.INTL | 日付/時刻 | serial 数値 of the date before or after a specified 数値 of workdays using parameters to indicate which and how many days are weekend daysを返す（Returns the serial number of the date before or after a specified number of workdays using parameters to indicate which and how many days are weekend days） | Yes |
| WRAPCOLS | 検索/参照 | Wraps the provided row or column of 値 by columns after a specified 数値 of elements（Wraps the provided row or column of values by columns after a specified number of elements） | No |
| WRAPROWS | 検索/参照 | Wraps the provided row or column of 値 by rows after a specified 数値 of elements（Wraps the provided row or column of values by rows after a specified number of elements） | No |
| XIRR | 財務 | internal rate of return for a schedule of cash flows that is not necessarily periodicを返す（Returns the internal rate of return for a schedule of cash flows that is not necessarily periodic） | Yes |
| XLOOKUP | 検索/参照 | Searches a 範囲 or an 配列, and returns an item corresponding to the first match it finds. If a match doesn't exist, then XLOOKUP can return the closest (approximate) match（Searches a range or an array, and returns an item corresponding to the first match it finds. If a match doesn't exist, then XLOOKUP can return the closest (approximate) match.） | No |
| XMATCH | 検索/参照 | relative position of an item in an 配列 or 範囲 of セルを返す（Returns the relative position of an item in an array or range of cells.） | No |
| XNPV | 財務 | cash flows that is not necessarily periodicのnet present 値 for a scheduleを返す（Returns the net present value for a schedule of cash flows that is not necessarily periodic） | Yes |
| XOR | 論理 | all argumentsのlogical exclusive ORを返す（Returns a logical exclusive OR of all arguments） | Yes |
| YEAR | 日付/時刻 | serial 数値をyearに変換する（Converts a serial number to a year） | Yes |
| YEARFRAC | 日付/時刻 | whole days between start_date and end_dateのyear fraction representing the 数値を返す（Returns the year fraction representing the number of whole days between start_date and end_date） | Yes |
| YIELD | 財務 | yield on a 定期利息を支払う証券を返す（Returns the yield on a security that pays periodic interest） | No |
| YIELDDISC | 財務 | annual yield for a discounted security; for example, a Treasury billを返す（Returns the annual yield for a discounted security; for example, a Treasury bill） | No |
| YIELDMAT | 財務 | 満期時に利息を支払う証券のannual yieldを返す（Returns the annual yield of a security that pays interest at maturity） | No |
| Z.TEST | 統計 | z-testのone-tailed 確率-値を返す（Returns the one-tailed probability-value of a z-test） | Yes |
| ZTEST | 互換性 | z-testのone-tailed 確率-値を返す（Returns the one-tailed probability-value of a z-test） | Yes |
