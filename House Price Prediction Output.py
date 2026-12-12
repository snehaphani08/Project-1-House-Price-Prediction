Python 3.12.1 (tags/v3.12.1:2305ca5, Dec  7 2023, 22:03:25) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.

=== RESTART: C:/Users/Admin/Desktop/housing_priceprediction1.py/house_priceprediction1.py ==
=================================================================
       HOUSING DATASET - DATA CLEANING AND EXPLORATION
=================================================================

Housing.csv was not found in the current folder.
Trying to download the dataset...
Dataset downloaded successfully.

STEP 1: DATASET LOADED SUCCESSFULLY
Original dataset shape: (545, 13)

First five rows:
   price  area  bedrooms  bathrooms  stories mainroad guestroom basement hotwaterheating airconditioning  parking prefarea furnishingstatus
13300000  7420         4          2        3      yes        no       no              no             yes        2      yes        furnished
12250000  8960         4          4        4      yes        no       no              no             yes        3       no        furnished
12250000  9960         3          2        2      yes        no      yes              no              no        2      yes   semi-furnished
12215000  7500         4          2        2      yes        no      yes              no             yes        3      yes        furnished
11410000  7420         4          1        2      yes       yes      yes              no             yes        2       no        furnished

=================================================================
STEP 2: UNDERSTANDING THE DATASET
=================================================================

Number of rows: 545
Number of columns: 13

Column names:
['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'parking', 'prefarea', 'furnishingstatus']

Dataset information:
<class 'pandas.DataFrame'>
RangeIndex: 545 entries, 0 to 544
Data columns (total 13 columns):
 #   Column            Non-Null Count  Dtype
---  ------            --------------  -----
 0   price             545 non-null    int64
 1   area              545 non-null    int64
 2   bedrooms          545 non-null    int64
 3   bathrooms         545 non-null    int64
 4   stories           545 non-null    int64
 5   mainroad          545 non-null    str  
 6   guestroom         545 non-null    str  
 7   basement          545 non-null    str  
 8   hotwaterheating   545 non-null    str  
 9   airconditioning   545 non-null    str  
 10  parking           545 non-null    int64
 11  prefarea          545 non-null    str  
 12  furnishingstatus  545 non-null    str  
dtypes: int64(6), str(7)
memory usage: 55.5 KB

Statistical summary:
               price          area    bedrooms   bathrooms     stories mainroad guestroom basement hotwaterheating airconditioning     parking prefarea furnishingstatus
count   5.450000e+02    545.000000  545.000000  545.000000  545.000000      545       545      545             545             545  545.000000      545              545
unique           NaN           NaN         NaN         NaN         NaN        2         2        2               2               2         NaN        2                3
top              NaN           NaN         NaN         NaN         NaN      yes        no       no              no              no         NaN       no   semi-furnished
freq             NaN           NaN         NaN         NaN         NaN      468       448      354             520             373         NaN      417              227
mean    4.766729e+06   5150.541284    2.965138    1.286239    1.805505      NaN       NaN      NaN             NaN             NaN    0.693578      NaN              NaN
std     1.870440e+06   2170.141023    0.738064    0.502470    0.867492      NaN       NaN      NaN             NaN             NaN    0.861586      NaN              NaN
min     1.750000e+06   1650.000000    1.000000    1.000000    1.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
25%     3.430000e+06   3600.000000    2.000000    1.000000    1.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
50%     4.340000e+06   4600.000000    3.000000    1.000000    2.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
75%     5.740000e+06   6360.000000    3.000000    2.000000    2.000000      NaN       NaN      NaN             NaN             NaN    1.000000      NaN              NaN
max     1.330000e+07  16200.000000    6.000000    4.000000    4.000000      NaN       NaN      NaN             NaN             NaN    3.000000      NaN              NaN

Data types:
price               int64
area                int64
bedrooms            int64
bathrooms           int64
stories             int64
mainroad              str
guestroom             str
basement              str
hotwaterheating       str
airconditioning       str
parking             int64
prefarea              str
furnishingstatus      str
dtype: object

=================================================================
STEP 3: CHECKING MISSING VALUES
=================================================================

Missing values in each column:
price               0
area                0
bedrooms            0
bathrooms           0
stories             0
mainroad            0
guestroom           0
basement            0
hotwaterheating     0
airconditioning     0
parking             0
prefarea            0
furnishingstatus    0
dtype: int64

Total missing values: 0

Missing value percentage:
price               0.0
area                0.0
bedrooms            0.0
bathrooms           0.0
stories             0.0
mainroad            0.0
guestroom           0.0
basement            0.0
hotwaterheating     0.0
airconditioning     0.0
parking             0.0
prefarea            0.0
furnishingstatus    0.0
dtype: float64

=================================================================
STEP 4: REMOVING DUPLICATE ROWS
=================================================================

Number of duplicate rows: 0
Shape after removing duplicates: (545, 13)

=================================================================
STEP 5: CLEANING DATA
=================================================================

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/house_priceprediction1.py", line 129
    for column in df.select_dtypes(include="object").columns:
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/house_priceprediction1.py", line 150
    categorical_columns = df.select_dtypes(include="object").columns
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.

Missing values after cleaning:
price               0
area                0
bedrooms            0
bathrooms           0
stories             0
mainroad            0
guestroom           0
basement            0
hotwaterheating     0
airconditioning     0
parking             0
prefarea            0
furnishingstatus    0
dtype: int64

Data cleaning completed.

=================================================================
STEP 6: FEATURE EXPLORATION
=================================================================

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/house_priceprediction1.py", line 173
    categorical_columns = df.select_dtypes(include="object").columns.tolist()
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.

Numerical features:
['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'parking']

Categorical features:
['mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'prefarea', 'furnishingstatus']

Number of unique values in each feature:
price : 219
area : 284
bedrooms : 6
bathrooms : 4
stories : 4
mainroad : 2
guestroom : 2
basement : 2
hotwaterheating : 2
airconditioning : 2
parking : 4
prefarea : 2
furnishingstatus : 3

Unique categories:

 mainroad : <StringArray>
['yes', 'no']
Length: 2, dtype: str

 guestroom : <StringArray>
['no', 'yes']
Length: 2, dtype: str

 basement : <StringArray>
['no', 'yes']
Length: 2, dtype: str

 hotwaterheating : <StringArray>
['no', 'yes']
Length: 2, dtype: str

 airconditioning : <StringArray>
['yes', 'no']
Length: 2, dtype: str

 prefarea : <StringArray>
['yes', 'no']
Length: 2, dtype: str

 furnishingstatus : <StringArray>
['furnished', 'semi-furnished', 'unfurnished']
Length: 3, dtype: str

=================================================================
STEP 7: FEATURE STATISTICS
=================================================================

Numerical feature statistics:
             price      area  bedrooms  bathrooms  stories  parking
count       545.00    545.00    545.00     545.00   545.00   545.00
mean    4766729.25   5150.54      2.97       1.29     1.81     0.69
std     1870439.62   2170.14      0.74       0.50     0.87     0.86
min     1750000.00   1650.00      1.00       1.00     1.00     0.00
25%     3430000.00   3600.00      2.00       1.00     1.00     0.00
50%     4340000.00   4600.00      3.00       1.00     2.00     0.00
75%     5740000.00   6360.00      3.00       2.00     2.00     1.00
max    13300000.00  16200.00      6.00       4.00     4.00     3.00

Category counts for mainroad
mainroad
yes    468
no      77

Category counts for guestroom
guestroom
no     448
yes     97

Category counts for basement
basement
no     354
yes    191

Category counts for hotwaterheating
hotwaterheating
no     520
yes     25

Category counts for airconditioning
airconditioning
no     373
yes    172

Category counts for prefarea
prefarea
no     417
yes    128

Category counts for furnishingstatus
furnishingstatus
semi-furnished    227
unfurnished       178
furnished         140

=================================================================
STEP 8: OUTLIER DETECTION
=================================================================
price -> Outliers: 15 | Lower limit: -35000.0 | Upper limit: 9205000.0
area -> Outliers: 12 | Lower limit: -540.0 | Upper limit: 10500.0
bedrooms -> Outliers: 12 | Lower limit: 0.5 | Upper limit: 4.5
bathrooms -> Outliers: 1 | Lower limit: -0.5 | Upper limit: 3.5
stories -> Outliers: 41 | Lower limit: -0.5 | Upper limit: 3.5
parking -> Outliers: 12 | Lower limit: -1.5 | Upper limit: 2.5

=================================================================
STEP 9: CREATING VISUALIZATIONS
=================================================================

=== RESTART: C:/Users/Admin/Desktop/housing_priceprediction1.py/house_priceprediction1.py ==
=================================================================
       HOUSING DATASET - DATA CLEANING AND EXPLORATION
=================================================================

STEP 1: DATASET LOADED SUCCESSFULLY
Original dataset shape: (545, 13)

First five rows:
   price  area  bedrooms  bathrooms  stories mainroad guestroom basement hotwaterheating airconditioning  parking prefarea furnishingstatus
13300000  7420         4          2        3      yes        no       no              no             yes        2      yes        furnished
12250000  8960         4          4        4      yes        no       no              no             yes        3       no        furnished
12250000  9960         3          2        2      yes        no      yes              no              no        2      yes   semi-furnished
12215000  7500         4          2        2      yes        no      yes              no             yes        3      yes        furnished
11410000  7420         4          1        2      yes       yes      yes              no             yes        2       no        furnished

=================================================================
STEP 2: UNDERSTANDING THE DATASET
=================================================================

Number of rows: 545
Number of columns: 13

Column names:
['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'parking', 'prefarea', 'furnishingstatus']

Dataset information:
<class 'pandas.DataFrame'>
RangeIndex: 545 entries, 0 to 544
Data columns (total 13 columns):
 #   Column            Non-Null Count  Dtype
---  ------            --------------  -----
 0   price             545 non-null    int64
 1   area              545 non-null    int64
 2   bedrooms          545 non-null    int64
 3   bathrooms         545 non-null    int64
 4   stories           545 non-null    int64
 5   mainroad          545 non-null    str  
 6   guestroom         545 non-null    str  
 7   basement          545 non-null    str  
 8   hotwaterheating   545 non-null    str  
 9   airconditioning   545 non-null    str  
 10  parking           545 non-null    int64
 11  prefarea          545 non-null    str  
 12  furnishingstatus  545 non-null    str  
dtypes: int64(6), str(7)
memory usage: 55.5 KB

Statistical summary:
               price          area    bedrooms   bathrooms     stories mainroad guestroom basement hotwaterheating airconditioning     parking prefarea furnishingstatus
count   5.450000e+02    545.000000  545.000000  545.000000  545.000000      545       545      545             545             545  545.000000      545              545
unique           NaN           NaN         NaN         NaN         NaN        2         2        2               2               2         NaN        2                3
top              NaN           NaN         NaN         NaN         NaN      yes        no       no              no              no         NaN       no   semi-furnished
freq             NaN           NaN         NaN         NaN         NaN      468       448      354             520             373         NaN      417              227
mean    4.766729e+06   5150.541284    2.965138    1.286239    1.805505      NaN       NaN      NaN             NaN             NaN    0.693578      NaN              NaN
std     1.870440e+06   2170.141023    0.738064    0.502470    0.867492      NaN       NaN      NaN             NaN             NaN    0.861586      NaN              NaN
min     1.750000e+06   1650.000000    1.000000    1.000000    1.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
25%     3.430000e+06   3600.000000    2.000000    1.000000    1.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
50%     4.340000e+06   4600.000000    3.000000    1.000000    2.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
75%     5.740000e+06   6360.000000    3.000000    2.000000    2.000000      NaN       NaN      NaN             NaN             NaN    1.000000      NaN              NaN
max     1.330000e+07  16200.000000    6.000000    4.000000    4.000000      NaN       NaN      NaN             NaN             NaN    3.000000      NaN              NaN

Data types:
price               int64
area                int64
bedrooms            int64
bathrooms           int64
stories             int64
mainroad              str
guestroom             str
basement              str
hotwaterheating       str
airconditioning       str
parking             int64
prefarea              str
furnishingstatus      str
dtype: object

=================================================================
STEP 3: CHECKING MISSING VALUES
=================================================================

Missing values in each column:
price               0
area                0
bedrooms            0
bathrooms           0
stories             0
mainroad            0
guestroom           0
basement            0
hotwaterheating     0
airconditioning     0
parking             0
prefarea            0
furnishingstatus    0
dtype: int64

Total missing values: 0

Missing value percentage:
price               0.0
area                0.0
bedrooms            0.0
bathrooms           0.0
stories             0.0
mainroad            0.0
guestroom           0.0
basement            0.0
hotwaterheating     0.0
airconditioning     0.0
parking             0.0
prefarea            0.0
furnishingstatus    0.0
dtype: float64

=================================================================
STEP 4: REMOVING DUPLICATE ROWS
=================================================================

Number of duplicate rows: 0
Shape after removing duplicates: (545, 13)

=================================================================
STEP 5: CLEANING DATA
=================================================================

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/house_priceprediction1.py", line 129
    for column in df.select_dtypes(include="object").columns:
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/house_priceprediction1.py", line 150
    categorical_columns = df.select_dtypes(include="object").columns
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.

Missing values after cleaning:
price               0
area                0
bedrooms            0
bathrooms           0
stories             0
mainroad            0
guestroom           0
basement            0
hotwaterheating     0
airconditioning     0
parking             0
prefarea            0
furnishingstatus    0
dtype: int64

Data cleaning completed.

=================================================================
STEP 6: FEATURE EXPLORATION
=================================================================

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/house_priceprediction1.py", line 173
    categorical_columns = df.select_dtypes(include="object").columns.tolist()
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.

Numerical features:
['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'parking']

Categorical features:
['mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'prefarea', 'furnishingstatus']

Number of unique values in each feature:
price : 219
area : 284
bedrooms : 6
bathrooms : 4
stories : 4
mainroad : 2
guestroom : 2
basement : 2
hotwaterheating : 2
airconditioning : 2
parking : 4
prefarea : 2
furnishingstatus : 3

Unique categories:

 mainroad : <StringArray>
['yes', 'no']
Length: 2, dtype: str

 guestroom : <StringArray>
['no', 'yes']
Length: 2, dtype: str

 basement : <StringArray>
['no', 'yes']
Length: 2, dtype: str

 hotwaterheating : <StringArray>
['no', 'yes']
Length: 2, dtype: str

 airconditioning : <StringArray>
['yes', 'no']
Length: 2, dtype: str

 prefarea : <StringArray>
['yes', 'no']
Length: 2, dtype: str

 furnishingstatus : <StringArray>
['furnished', 'semi-furnished', 'unfurnished']
Length: 3, dtype: str

=================================================================
STEP 7: FEATURE STATISTICS
=================================================================

Numerical feature statistics:
             price      area  bedrooms  bathrooms  stories  parking
count       545.00    545.00    545.00     545.00   545.00   545.00
mean    4766729.25   5150.54      2.97       1.29     1.81     0.69
std     1870439.62   2170.14      0.74       0.50     0.87     0.86
min     1750000.00   1650.00      1.00       1.00     1.00     0.00
25%     3430000.00   3600.00      2.00       1.00     1.00     0.00
50%     4340000.00   4600.00      3.00       1.00     2.00     0.00
75%     5740000.00   6360.00      3.00       2.00     2.00     1.00
max    13300000.00  16200.00      6.00       4.00     4.00     3.00

Category counts for mainroad
mainroad
yes    468
no      77

Category counts for guestroom
guestroom
no     448
yes     97

Category counts for basement
basement
no     354
yes    191

Category counts for hotwaterheating
hotwaterheating
no     520
yes     25

Category counts for airconditioning
airconditioning
no     373
yes    172

Category counts for prefarea
prefarea
no     417
yes    128

Category counts for furnishingstatus
furnishingstatus
semi-furnished    227
unfurnished       178
furnished         140

=================================================================
STEP 8: OUTLIER DETECTION
=================================================================
price -> Outliers: 15 | Lower limit: -35000.0 | Upper limit: 9205000.0
area -> Outliers: 12 | Lower limit: -540.0 | Upper limit: 10500.0
bedrooms -> Outliers: 12 | Lower limit: 0.5 | Upper limit: 4.5
bathrooms -> Outliers: 1 | Lower limit: -0.5 | Upper limit: 3.5
stories -> Outliers: 41 | Lower limit: -0.5 | Upper limit: 3.5
parking -> Outliers: 12 | Lower limit: -1.5 | Upper limit: 2.5

=================================================================
STEP 9: CREATING VISUALIZATIONS
=================================================================

=================================================================
STEP 10: SAVING CLEANED DATASET
=================================================================

Cleaned dataset saved successfully as: Cleaned_Housing.csv
Final dataset shape: (545, 13)

=================================================================
                 PROJECT COMPLETED
=================================================================

Original number of rows: 545
Final number of rows: 545
Number of columns: 13
Duplicate rows removed: 0
Missing values remaining: 0

Final cleaned dataset - first five rows:
   price  area  bedrooms  bathrooms  stories mainroad guestroom basement hotwaterheating airconditioning  parking prefarea furnishingstatus
13300000  7420         4          2        3      yes        no       no              no             yes        2      yes        furnished
12250000  8960         4          4        4      yes        no       no              no             yes        3       no        furnished
12250000  9960         3          2        2      yes        no      yes              no              no        2      yes   semi-furnished
12215000  7500         4          2        2      yes        no      yes              no             yes        3      yes        furnished
11410000  7420         4          1        2      yes       yes      yes              no             yes        2       no        furnished

Files created:
- Cleaned_Housing.csv

Thank you! Housing Data Analysis is completed.

Press Enter to close the program...
========== RESTART: C:/Users/Admin/Desktop/housing_priceprediction1.py/code2.0.py ==========
Libraries imported successfully!
\nSTEP 1: LOAD DATASET
Dataset loaded successfully!
   price  area  bedrooms  bathrooms  stories mainroad guestroom basement hotwaterheating airconditioning  parking prefarea furnishingstatus
13300000  7420         4          2        3      yes        no       no              no             yes        2      yes        furnished
12250000  8960         4          4        4      yes        no       no              no             yes        3       no        furnished
12250000  9960         3          2        2      yes        no      yes              no              no        2      yes   semi-furnished
12215000  7500         4          2        2      yes        no      yes              no             yes        3      yes        furnished
11410000  7420         4          1        2      yes       yes      yes              no             yes        2       no        furnished
\nSTEP 2: DATASET EXPLORATION
Shape: (545, 13)
Columns: ['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'parking', 'prefarea', 'furnishingstatus']
\nInformation:
<class 'pandas.DataFrame'>
RangeIndex: 545 entries, 0 to 544
Data columns (total 13 columns):
 #   Column            Non-Null Count  Dtype
---  ------            --------------  -----
 0   price             545 non-null    int64
 1   area              545 non-null    int64
 2   bedrooms          545 non-null    int64
 3   bathrooms         545 non-null    int64
 4   stories           545 non-null    int64
 5   mainroad          545 non-null    str  
 6   guestroom         545 non-null    str  
 7   basement          545 non-null    str  
 8   hotwaterheating   545 non-null    str  
 9   airconditioning   545 non-null    str  
 10  parking           545 non-null    int64
 11  prefarea          545 non-null    str  
 12  furnishingstatus  545 non-null    str  
dtypes: int64(6), str(7)
memory usage: 55.5 KB
\nStatistical summary:
               price          area    bedrooms   bathrooms     stories mainroad guestroom basement hotwaterheating airconditioning     parking prefarea furnishingstatus
count   5.450000e+02    545.000000  545.000000  545.000000  545.000000      545       545      545             545             545  545.000000      545              545
unique           NaN           NaN         NaN         NaN         NaN        2         2        2               2               2         NaN        2                3
top              NaN           NaN         NaN         NaN         NaN      yes        no       no              no              no         NaN       no   semi-furnished
freq             NaN           NaN         NaN         NaN         NaN      468       448      354             520             373         NaN      417              227
mean    4.766729e+06   5150.541284    2.965138    1.286239    1.805505      NaN       NaN      NaN             NaN             NaN    0.693578      NaN              NaN
std     1.870440e+06   2170.141023    0.738064    0.502470    0.867492      NaN       NaN      NaN             NaN             NaN    0.861586      NaN              NaN
min     1.750000e+06   1650.000000    1.000000    1.000000    1.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
25%     3.430000e+06   3600.000000    2.000000    1.000000    1.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
50%     4.340000e+06   4600.000000    3.000000    1.000000    2.000000      NaN       NaN      NaN             NaN             NaN    0.000000      NaN              NaN
75%     5.740000e+06   6360.000000    3.000000    2.000000    2.000000      NaN       NaN      NaN             NaN             NaN    1.000000      NaN              NaN
max     1.330000e+07  16200.000000    6.000000    4.000000    4.000000      NaN       NaN      NaN             NaN             NaN    3.000000      NaN              NaN
\nSTEP 3: MISSING VALUES AND DUPLICATES
Missing values:
price               0
area                0
bedrooms            0
bathrooms           0
stories             0
mainroad            0
guestroom           0
basement            0
hotwaterheating     0
airconditioning     0
parking             0
prefarea            0
furnishingstatus    0
dtype: int64
Duplicate rows: 0
\nSTEP 4: DATA CLEANING

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/code2.0.py", line 52
    for col in df.select_dtypes(include="object").columns:
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/code2.0.py", line 80
    for col in df.select_dtypes(include="object").columns:
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.
Cleaning completed.
Cleaned shape: (545, 13)
Remaining missing values: 0
\nSTEP 5: FEATURE EXPLORATION

Warning (from warnings module):
  File "C:/Users/Admin/Desktop/housing_priceprediction1.py/code2.0.py", line 92
    categorical_cols = df.select_dtypes(include="object").columns.tolist()
Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.
See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.
Numerical features: ['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'parking']
Categorical features: ['mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'prefarea', 'furnishingstatus']
\n price - unique values: 219
\n area - unique values: 284
\n bedrooms - unique values: 6
\n bathrooms - unique values: 4
\n stories - unique values: 4
\n mainroad - unique values: 2
mainroad
yes    468
no      77
\n guestroom - unique values: 2
guestroom
no     448
yes     97
\n basement - unique values: 2
basement
no     354
yes    191
\n hotwaterheating - unique values: 2
hotwaterheating
no     520
yes     25
\n airconditioning - unique values: 2
airconditioning
no     373
yes    172
\n parking - unique values: 4
\n prefarea - unique values: 2
prefarea
no     417
yes    128
\n furnishingstatus - unique values: 3
furnishingstatus
semi-furnished    227
unfurnished       178
furnished         140
\nSTEP 6: DATA VISUALIZATION
