# CoronaVirus Exploratory Data Analysis

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2020-02-01T09:00:00.001-08:00
- **Last updated:** 2023-07-13T10:02:33.263-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2020/02/coronavirus-exploratory-data-analysis.html](https://honeyvig.blogspot.com/2020/02/coronavirus-exploratory-data-analysis.html)
- **Blogger post ID:** `258816378595862435`

---

####
In this post we are going to see how
to apply EDA in live problems. For that we taken the coronavirus data
set from kaggle and going to apply EDA . This post will help the
beginners to learn how to apply EDA in data science field.

####

####
What is Coronavirus

2019 Novel Coronavirus (2019-nCoV) is a virus (more specifically, a
coronavirus) identified as the cause of an outbreak of respiratory
illness first detected in Wuhan, China. Early on, many of the patients
in the outbreak in Wuhan, China reportedly had some link to a large
seafood and animal market, suggesting animal-to-person spread. However, a
 growing number of patients reportedly have not had exposure to animal
markets, indicating person-to-person spread is occurring. At this time,
it’s unclear how easily or sustainably this virus is spreading between
people - CDC

This dataset has daily level information on the number of affected cases, deaths and recovery from 2019 novel coronavirus.

The data is available from 22 Jan 2020.

####
Define the Problem

Coronaviruses are a large family of viruses that are common in many
different species of animals, including camels, cattle, cats, and bats.
Rarely, animal coronaviruses can infect people and then spread between
people such as with MERS, SARS, and now with 2019-nCoV.

Outbreaks of novel virus infections among people are always of public
health concern. The risk from these outbreaks depends on characteristics
 of the virus, including whether and how well it spreads between people,
 the severity of resulting illness, and the medical or other measures
available to control the impact of the virus (for example, vaccine or
treatment medications).

This is a very serious public health threat. The fact that this virus
has caused severe illness and sustained person-to-person spread in China
 is concerning, but it’s unclear how the situation in the United States
will unfold at this time.

The risk to individuals is dependent on exposure. At this time, some
people will have an increased risk of infection, for example healthcare
workers caring for 2019-nCoV patients and other close contacts. For the
general American public, who are unlikely to be exposed to this virus,
the immediate health risk from 2019-nCoV is considered low. The goal of
the ongoing U.S. public health response is to prevent sustained spread
of 2019-nCov in this country.

####
Precautions

Health authorities and scientists say the same precautions against other
 viral illnesses can be used: wash your hands frequently, cover up your
coughs, try not to touch your face. And anyone who does come down with
the virus should be placed in isolation. "Considering that substantial
numbers of patients with SARS and MERS were infected in health-care
settings", precautions need to be taken to prevent that happening again,
 the Chinese team warned in The Lancet.

####
Coronavirus Exploratory Data Analysis

We can explore the analysis of the corona virus affected stats

```text
%matplotlib inline
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

```

The data source is from [https://www.kaggle.com/sudalairajkumar/novel-corona-virus-2019-dataset](https://www.kaggle.com/sudalairajkumar/novel-corona-virus-2019-dataset)

```text
1
2
```

```text
nCov_df = pd.read_csv('2019_nCoV_data.csv')
nCov_df.columns

```

The output is

```text
Index(['Sno', 'Date', 'Province/State', 'Country', 'Last Update', 'Confirmed',
       'Deaths', 'Recovered'],
      dtype='object')

```

**Column Description**

- Sno - Serial number

- Date - Date and time of the observation in MM/DD/YYYY HH:MM:SS

- Province / State - Province or state of the observation (Could be empty when missing)

- Country - Country of observation

- Last Update - Time in UTC at which the row is updated for the given
province or country. (Not standardised currently. So please clean them
before using it)

- Confirmed - Number of confirmed cases

- Deaths - Number of deaths

- Recovered - Number of recovered cases

The sample data are given below,

```text
nCov_df.head()

```

the output is given below,

```text
 Sno Date Province/State Country Last Update Confirmed Deaths Recovered
0 1 01/22/2020 12:00:00 Anhui China 01/22/2020 12:00:00 1.0 0.0 0.0
1 2 01/22/2020 12:00:00 Beijing China 01/22/2020 12:00:00 14.0 0.0 0.0
2 3 01/22/2020 12:00:00 Chongqing China 01/22/2020 12:00:00 6.0 0.0 0.0
3 4 01/22/2020 12:00:00 Fujian China 01/22/2020 12:00:00 1.0 0.0 0.0
4 5 01/22/2020 12:00:00 Gansu China 01/22/2020 12:00:00 0.0 0.0 0.0

```

```text
nCov_df.info()

the output is,
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 1199 entries, 0 to 1198
Data columns (total 8 columns):
Sno               1199 non-null int64
Date              1199 non-null object
Province/State    888 non-null object
Country           1199 non-null object
Last Update       1199 non-null object
Confirmed         1199 non-null float64
Deaths            1199 non-null float64
Recovered         1199 non-null float64
dtypes: float64(3), int64(1), object(4)
memory usage: 75.0+ KB

```

Based on the above information ,The Province/State having some missing values

```text
nCov_df.describe()

the output is,

 Sno Confirmed Deaths Recovered
count 1199.000000 1199.000000 1199.000000 1199.000000
mean 600.000000 276.213511 5.961635 14.617181
std 346.265794 1966.264622 58.082724 103.959136
min 1.000000 0.000000 0.000000 0.000000
25% 300.500000 2.000000 0.000000 0.000000
50% 600.000000 10.000000 0.000000 0.000000
75% 899.500000 82.000000 0.000000 2.000000
max 1199.000000 31728.000000 974.000000 2222.000000

```

```text
nCov_df[['Confirmed', 'Deaths', 'Recovered']].sum().plot(kind='bar')

```

The out put of the above line is ,

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjYYgGw6x9vTx1un_O2LWA7HAvP13XS6amjsLVavWGmRBhy3qrbNqwDS0SLOln49MBm6KVDCOHtNnVrI8M5YPSUzA38a2a3KjayM_PRH_yUwL1gTvvdgvDewmZ6N56DW0xs8pxCmLAN-Fs/s1600/output_13_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjYYgGw6x9vTx1un_O2LWA7HAvP13XS6amjsLVavWGmRBhy3qrbNqwDS0SLOln49MBm6KVDCOHtNnVrI8M5YPSUzA38a2a3KjayM_PRH_yUwL1gTvvdgvDewmZ6N56DW0xs8pxCmLAN-Fs/s1600/output_13_1.png)

####
Observations

- The data set is contains many countries like China, Japan, US, India and so on.

- The comparison of confirmed with Recovered, It clearly states that the recovery action from virus is dead slow.

- The data clearly indicating the spread of virus

####
Data Clean up

**Removing the unwanted columns from the data**

```text
nCov_df.drop(['Sno', 'Last Update'], axis=1, inplace=True)

```

```text
nCov_df.columns

The result is

Index(['Date', 'Province/State', 'Country', 'Confirmed', 'Deaths',
       'Recovered'],
      dtype='object')

```

**Converted the date data type object into datetime**

```text
nCov_df['Date'] = nCov_df['Date'].apply(pd.to_datetime)

```

```text
nCov_df['Date'].head()

The result is

0   2020-01-22 12:00:00
1   2020-01-22 12:00:00
2   2020-01-22 12:00:00
3   2020-01-22 12:00:00
4   2020-01-22 12:00:00
Name: Date, dtype: datetime64[ns]

```

**Replacing the wrongly mapped country value towards states**

```text
nCov_df[nCov_df['Province/State'] == 'Taiwan']['Country'] = 'Taiwan'
nCov_df[nCov_df['Province/State'] == 'Hong Kong']['Country'] = 'Hong Kong'

```

```text
nCov_df.replace({'Country': 'Mainland China'}, 'China', inplace=True)

```

**Listing all the countries which is affected with corona virus**

```text
nCov_df['Country'].unique()

The result is

array(['China', 'US', 'Japan', 'Thailand', 'South Korea',
       'Mainland China', 'Hong Kong', 'Macau', 'Taiwan', 'Singapore',
       'Philippines', 'Malaysia', 'Vietnam', 'Australia', 'Mexico',
       'Brazil', 'France', 'Nepal', 'Canada', 'Cambodia', 'Sri Lanka',
       'Ivory Coast', 'Germany', 'Finland', 'United Arab Emirates',
       'India', 'Italy', 'Sweden', 'Russia', 'Spain', 'UK', 'Belgium',
       'Others'], dtype=object)

```

**Country based virus affected people information**

```text
nCov_df.groupby(['Country']).Confirmed.count().reset_index().sort_values(['Country'], ascending = True)

The output is,

 Country Confirmed
0 Australia 56
1 Belgium 7
2 Brazil 1
3 Cambodia 15
4 Canada 38
5 China 618
6 Finland 13
7 France 18
8 Germany 15
9 Hong Kong 19
10 India 12
11 Italy 12
12 Ivory Coast 1
13 Japan 20
14 Macau 19
15 Malaysia 18
16 Mexico 1
17 Nepal 17
18 Others 4
19 Philippines 13
20 Russia 11
21 Singapore 19
22 South Korea 20
23 Spain 11
24 Sri Lanka 15
25 Sweden 11
26 Taiwan 19
27 Thailand 20
28 UK 11
29 US 113
30 United Arab Emirates 13
31 Vietnam 19

```

**Top most Severely affected countries**

```text
nCov_df.groupby(['Country']).Confirmed.count().reset_index().sort_values(['Confirmed'], ascending=False).head(10)

The output is,

 Country Confirmed
5 China 618
29 US 113
0 Australia 56
4 Canada 38
13 Japan 20
27 Thailand 20
22 South Korea 20
26 Taiwan 19
21 Singapore 19
14 Macau 19

```

**List all the Provinces/States that were affected with Virus**

```text
nCov_df['Province/State'].unique()

The output is

array(['Anhui', 'Beijing', 'Chongqing', 'Fujian', 'Gansu', 'Guangdong',
       'Guangxi', 'Guizhou', 'Hainan', 'Hebei', 'Heilongjiang', 'Henan',
       'Hong Kong', 'Hubei', 'Hunan', 'Inner Mongolia', 'Jiangsu',
       'Jiangxi', 'Jilin', 'Liaoning', 'Macau', 'Ningxia', 'Qinghai',
       'Shaanxi', 'Shandong', 'Shanghai', 'Shanxi', 'Sichuan', 'Taiwan',
       'Tianjin', 'Tibet', 'Washington', 'Xinjiang', 'Yunnan', 'Zhejiang',
       nan, 'Chicago', 'Illinois', 'California', 'Arizona', 'Ontario',
       'New South Wales', 'Victoria', 'Bavaria', 'British Columbia',
       'Queensland', 'Chicago, IL', 'South Australia', 'Boston, MA',
       'Los Angeles, CA', 'Orange, CA', 'Santa Clara, CA', 'Seattle, WA',
       'Tempe, AZ', 'Toronto, ON', 'San Benito, CA', 'London, ON',
       'Madison, WI', 'Cruise Ship', 'Diamond Princess cruise ship'],
      dtype=object)

```

**Impact in india**

```text
nCov_df[nCov_df.Country == 'India']

The output is,

 Date Province/State Country Confirmed Deaths Recovered
432 2020-01-30 21:30:00 NaN India 1.0 0.0 0.0
491 2020-01-31 19:00:00 NaN India 1.0 0.0 0.0
552 2020-02-01 23:00:00 NaN India 1.0 0.0 0.0
611 2020-02-02 21:00:00 NaN India 2.0 0.0 0.0
675 2020-02-03 21:40:00 NaN India 3.0 0.0 0.0
745 2020-02-04 22:00:00 NaN India 3.0 0.0 0.0
815 2020-02-05 12:20:00 NaN India 3.0 0.0 0.0
885 2020-02-06 20:05:00 NaN India 3.0 0.0 0.0
958 2020-02-07 20:24:00 NaN India 3.0 0.0 0.0
1030 2020-02-08 23:04:00 NaN India 3.0 0.0 0.0
1102 2020-02-09 23:20:00 NaN India 3.0 0.0 0.0
1175 2020-02-10 19:30:00 NaN India 3.0 0.0 0.0

```

**Country most affected**

```text
nCov_df.groupby(['Country']).Confirmed.max().reset_index().sort_values(['Confirmed'], ascending=False).head(20).plot(x='Country',
                                                                                                                      kind='bar', figsize=(12,6))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEigSwbAhixq83HTgedjzQa6JdKqORedcbZAeHOHuI8Vbo9kEvGnATN_mLgFYVu2Rzzo7rTw7sOzWIFYFfAkCSdBB3qqsvLrxzw9ThSfIUzwIT3xQ8a2ux_lB9qePATAC8B1PPw5UueStZw/s640/output_44_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEigSwbAhixq83HTgedjzQa6JdKqORedcbZAeHOHuI8Vbo9kEvGnATN_mLgFYVu2Rzzo7rTw7sOzWIFYFfAkCSdBB3qqsvLrxzw9ThSfIUzwIT3xQ8a2ux_lB9qePATAC8B1PPw5UueStZw/s1600/output_44_1.png)

**Country most recovered**

```text
nCov_df.groupby(['Country']).Recovered.max().reset_index().sort_values(['Recovered'], ascending=False).head(20).plot(x='Country',
                                                                                                                      kind='bar', figsize=(12,6))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjO5V636p5W1k1V9ZOcEsPLkFAkxTv6-Z9-sUeFGLx6XLPCWrHyXpIhrC1LSbQR23m6iQEFIu5l036AM_M7GlrOKAaSfJHjrLKBJeqIqj1bz7PNgFJ0M8MI3acwiBcG9JYgaa75Hv3KOnA/s640/output_46_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjO5V636p5W1k1V9ZOcEsPLkFAkxTv6-Z9-sUeFGLx6XLPCWrHyXpIhrC1LSbQR23m6iQEFIu5l036AM_M7GlrOKAaSfJHjrLKBJeqIqj1bz7PNgFJ0M8MI3acwiBcG9JYgaa75Hv3KOnA/s1600/output_46_1.png)

**Country faced more deaths over the world**

```text
nCov_df.groupby(['Country']).Deaths.max().reset_index().sort_values(['Deaths'], ascending=False).head(20).plot(x='Country',
                                                                                                                      kind='bar', figsize=(12,6))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj1FiGlrgwjPU4H3vS6_svSKPZZrFhwjJxKoy7RrnCjAg4-atg0tZnwETMDY8baJaho7rDifWeCrH_C1CJCgsxkzbCqx1FiXTjFDBYZdYAFEUBTrjmj8u_4ocyCEimS_VQXS1XSdMA4sNM/s640/output_48_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj1FiGlrgwjPU4H3vS6_svSKPZZrFhwjJxKoy7RrnCjAg4-atg0tZnwETMDY8baJaho7rDifWeCrH_C1CJCgsxkzbCqx1FiXTjFDBYZdYAFEUBTrjmj8u_4ocyCEimS_VQXS1XSdMA4sNM/s1600/output_48_1.png)

**Recovery vs Deaths in world wide**

```text
nCov_df[['Country', 'Deaths', 'Recovered']].groupby('Country').max().plot(kind='bar', figsize=(12, 7))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgcGHaHVYx-CwU4JfksvyqL4jguOaIh6u1X_9h8vnT4sxtVIqSVNJP-0pNGpwWjMJKQOWdm1i9pkyOcz5cMZX2RkuLscdif6-dXEgnX0PYRFvMkOt3tQl-CmYcGD9wtCoBIxL4IrZ7BCUY/s640/output_50_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgcGHaHVYx-CwU4JfksvyqL4jguOaIh6u1X_9h8vnT4sxtVIqSVNJP-0pNGpwWjMJKQOWdm1i9pkyOcz5cMZX2RkuLscdif6-dXEgnX0PYRFvMkOt3tQl-CmYcGD9wtCoBIxL4IrZ7BCUY/s1600/output_50_1.png)

**Recovery vs Deaths in world wide other than China**

```text
nCov_df[nCov_df['Country'] != 'China'][['Country', 'Deaths', 'Recovered']].groupby('Country').max().plot(kind='bar', figsize=(12, 7))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh7XgLLbdTh_l9qMowXLf_5Sj6Me2pQxJXrnGpVxNAPvnnxngbH0afrECMS7-yQZao6odHlQhGDZw-5S82t3ZRbK_V16Bo9tqbXYp5kgjLsBg-qUn_5abk-85Cf9UWsuGmZUwCGD-6zmMc/s640/output_52_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh7XgLLbdTh_l9qMowXLf_5Sj6Me2pQxJXrnGpVxNAPvnnxngbH0afrECMS7-yQZao6odHlQhGDZw-5S82t3ZRbK_V16Bo9tqbXYp5kgjLsBg-qUn_5abk-85Cf9UWsuGmZUwCGD-6zmMc/s1600/output_52_1.png)

**Philippines clearly show that the no recovered happen**

```text
nCov_df[nCov_df['Country'] == 'Philippines'][['Country', 'Confirmed', 'Deaths', 'Recovered']].groupby('Country').max().plot(kind='bar')

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjSCKseCKLZ9prJCspWtdcHjk2Nh1s3T7LbuXAIbPKnoWYdfp7f9_EKNtJ8flGsulTaAANIcIgt2Wk9MZBjQRzoyZf7lO2nO2IqO_GG5dvuAsQ48i-P5r3WcYftapY3WQPvzL1j-4Dzr9U/s400/output_55_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjSCKseCKLZ9prJCspWtdcHjk2Nh1s3T7LbuXAIbPKnoWYdfp7f9_EKNtJ8flGsulTaAANIcIgt2Wk9MZBjQRzoyZf7lO2nO2IqO_GG5dvuAsQ48i-P5r3WcYftapY3WQPvzL1j-4Dzr9U/s1600/output_55_1.png)

**When did Virus Confirmed initially?**

```text
nCov_df['Date'].min()

The result is,

Timestamp('2020-01-22 12:00:00')

```

**When was the Virus Confirmed recently?**

```text
nCov_df['Date'].max()

The output is,

Timestamp('2020-02-10 19:30:00')

```

**How many total no.of persons were identified with Virus on each day**

```text
nCov_df.groupby('Date')[['Confirmed', 'Deaths', 'Recovered']].max().reset_index()

The output is,

Date Confirmed Deaths Recovered
0 2020-01-22 12:00:00 444.0 0.0 0.0
1 2020-01-23 12:00:00 444.0 17.0 28.0
2 2020-01-24 12:00:00 549.0 24.0 31.0
3 2020-01-25 22:00:00 1052.0 52.0 42.0
4 2020-01-26 23:00:00 1423.0 76.0 44.0
5 2020-01-27 20:30:00 2714.0 100.0 47.0
6 2020-01-28 23:00:00 3554.0 125.0 80.0
7 2020-01-29 21:00:00 4586.0 162.0 90.0
8 2020-01-30 21:30:00 5806.0 204.0 116.0
9 2020-01-31 19:00:00 7153.0 249.0 169.0
10 2020-02-01 23:00:00 9074.0 294.0 215.0
11 2020-02-02 21:00:00 11177.0 350.0 295.0
12 2020-02-03 21:40:00 13522.0 414.0 396.0
13 2020-02-04 22:00:00 16678.0 479.0 522.0
14 2020-02-05 12:20:00 16678.0 479.0 538.0
15 2020-02-06 20:05:00 22112.0 618.0 817.0
16 2020-02-07 20:24:00 22112.0 618.0 867.0
17 2020-02-08 23:04:00 27100.0 780.0 1440.0
18 2020-02-09 23:20:00 29631.0 871.0 1795.0
19 2020-02-10 19:30:00 31728.0 974.0 2222.0

```

**Case confirmed for each countries**

```text
nCov_df.groupby(['Country']).Confirmed.max().reset_index().plot(x='Country', kind='bar', figsize=(10,6))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9rnG2m2bjXgOtOrRbf4AsInb7Yf3QsxndNMhKlvB5jbrYIIiq0u1FyT5MFgKvUYSkG8dsFl9KN8sNV7cc_YWDC74F8TPehx2yc5uoDs60bc3zLDv73zbqP8dXB02PaS6W4mY0npEqbec/s400/output_63_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9rnG2m2bjXgOtOrRbf4AsInb7Yf3QsxndNMhKlvB5jbrYIIiq0u1FyT5MFgKvUYSkG8dsFl9KN8sNV7cc_YWDC74F8TPehx2yc5uoDs60bc3zLDv73zbqP8dXB02PaS6W4mY0npEqbec/s1600/output_63_1.png)

**Case confirmed other than China**

```text
nCov_df[nCov_df['Country'] != 'China'].groupby(['Country']).Confirmed.max().reset_index().plot(x='Country', kind='bar', figsize=(10,6))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVi6f37zPwLf9z5QrHv6chjhHs4TJWYoaeFW8S-Gac0P_4E2ri9jwR3IgyKXm0CcF0W6gZ-05qFN3oEk6goQOpdUGLbn2FYjTomQH-pdciXU1raJMgruqWFEYHaD9OFLSHOXzH9BrTm3c/s400/output_65_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVi6f37zPwLf9z5QrHv6chjhHs4TJWYoaeFW8S-Gac0P_4E2ri9jwR3IgyKXm0CcF0W6gZ-05qFN3oEk6goQOpdUGLbn2FYjTomQH-pdciXU1raJMgruqWFEYHaD9OFLSHOXzH9BrTm3c/s1600/output_65_1.png)

**The virus spreadness over the confirmed, Deaths and Recovered in globally**

```text
nCov_df.groupby('Date')[['Confirmed', 'Deaths', 'Recovered']].max().reset_index().plot(x='Date',
                                                                                      y=['Confirmed', 'Deaths', 'Recovered'],
                                                                                      figsize=(12, 7))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhTNe0BL6dbsS8wQZMA_CO_tiJ73tes35RYf7l0VmxVqZ6bjFjtZK4p0SpIKXIKNLsIUiVtavea6C0WhfAbp9578dOARPCix33e0dNMstJUyd8HnnLGwMzjKm-hWkThxvQaI9HecVEaQR4/s640/output_67_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhTNe0BL6dbsS8wQZMA_CO_tiJ73tes35RYf7l0VmxVqZ6bjFjtZK4p0SpIKXIKNLsIUiVtavea6C0WhfAbp9578dOARPCix33e0dNMstJUyd8HnnLGwMzjKm-hWkThxvQaI9HecVEaQR4/s1600/output_67_1.png)

**Spreadness of virus , Deaths and recovery data other than China**

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgiojf6TysxvydVCPEqwFZ6OC-sYZ8UTjkU07Y5JqF9Fm2iry-ZkRH-c0cL3xvw_NjuaIFYIgFz3j6o6AoKpQ_XbGdF4VkW32-ura-gXRVDYiBwTJa_PUNJQHh2RppcXZFGKRCPXLhLqh8/s640/output_69_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgiojf6TysxvydVCPEqwFZ6OC-sYZ8UTjkU07Y5JqF9Fm2iry-ZkRH-c0cL3xvw_NjuaIFYIgFz3j6o6AoKpQ_XbGdF4VkW32-ura-gXRVDYiBwTJa_PUNJQHh2RppcXZFGKRCPXLhLqh8/s1600/output_69_1.png)

**List the States in China which were affected**

```text
nCov_df[nCov_df['Country'] == 'China'].groupby('Province/State')[['Confirmed']].count().reset_index().plot(x='Province/State',
                                                                                      y=['Confirmed'],kind='bar',
                                                                                      figsize=(12, 7))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi96YwslxNzDNcOB2uqee27um-cqfaPgJC1UptmKRyxn-xT9RUm6SdQBZb03gp4n-v_gpfgtHC61WPQzSoG-jrMGhP9HRiTiDo5fne_E9EnkKwdflzjg01M9H0h7UiXMwS0sQdbYpNdjnA/s400/output_72_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi96YwslxNzDNcOB2uqee27um-cqfaPgJC1UptmKRyxn-xT9RUm6SdQBZb03gp4n-v_gpfgtHC61WPQzSoG-jrMGhP9HRiTiDo5fne_E9EnkKwdflzjg01M9H0h7UiXMwS0sQdbYpNdjnA/s1600/output_72_1.png)

```text
nCov_df[nCov_df.Country == 'China'][['Province/State', 'Deaths', 'Recovered']].groupby('Province/State').max().plot(kind='bar',
                                                                                                                   figsize=(12, 7))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEheH557V16w1M5DSH8GNrLV8HOWaR32ds56a758TBaqcunCPYhS3LlkdzbI8y7ulqqate7HbPfSpGnCBBfkwbWUwPYbgXoEPdXm7D7rS5WLvk9VItI-081IxEYGKAzPFm9IxUL9kluoG8I/s640/output_73_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEheH557V16w1M5DSH8GNrLV8HOWaR32ds56a758TBaqcunCPYhS3LlkdzbI8y7ulqqate7HbPfSpGnCBBfkwbWUwPYbgXoEPdXm7D7rS5WLvk9VItI-081IxEYGKAzPFm9IxUL9kluoG8I/s1600/output_73_1.png)

**Countries those have worst recovery services**

```text
nCov_df[nCov_df['Recovered'] < nCov_df['Deaths']][['Country', 'Confirmed', 'Deaths', 'Recovered']].groupby('Country').max().plot(kind='bar')

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiHoGxSer5LilNwAwVBMCm5qSeXWXQ7ZOZdSzrppPhGCnlxJxRtK10QkwL-xnwvzcjWwKbS5ztKGSYpnB3LoYy3K3_p8T2O-ZhUQOgrVic-8_e0npdqhZKj8YVhrn-sOG9OeAgSWjYzIJE/s400/output_77_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiHoGxSer5LilNwAwVBMCm5qSeXWXQ7ZOZdSzrppPhGCnlxJxRtK10QkwL-xnwvzcjWwKbS5ztKGSYpnB3LoYy3K3_p8T2O-ZhUQOgrVic-8_e0npdqhZKj8YVhrn-sOG9OeAgSWjYzIJE/s1600/output_77_1.png)

**Countries death rate high and 0 recovery rate**

```text
nCov_df[(nCov_df['Recovered'] < nCov_df['Deaths'])&(nCov_df['Country'] != 'China')][['Country', 'Confirmed', 'Deaths', 'Recovered']].groupby('Country').max().plot(kind='bar',
figsize=(12,7))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhSA6Wd3f2XE1FbErML62A4vdtjUuuexG48SL0ul_mB9kqxMS1MMiIK18CbATffKFi0ryUo4Iv4VZ90gyPNkYlen_dWsYuX_stQvlIatOYtM5Hd4-QgoS3rKzz9wPF21yTHr3g4ukaVSjM/s640/output_79_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhSA6Wd3f2XE1FbErML62A4vdtjUuuexG48SL0ul_mB9kqxMS1MMiIK18CbATffKFi0ryUo4Iv4VZ90gyPNkYlen_dWsYuX_stQvlIatOYtM5Hd4-QgoS3rKzz9wPF21yTHr3g4ukaVSjM/s1600/output_79_1.png)

In those countries are having the more infacted people along with hign deaths. There is no recovery happened.

**Very slow recovery in china**

```text
nCov_df[(nCov_df['Country'] == 'China') & (nCov_df['Recovered'] == 0 )&( nCov_df['Deaths'] != 0)][['Province/State', 'Confirmed', 'Deaths', 'Recovered']].groupby('Province/State').max().plot(kind='bar',
figsize=(12, 7))

```

[![Article image](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhC5BOqiJUOmH8k5g6bu-gRFqKYMYRaUarEjtan58FapMq3WYJfMAdjJYfJ7Qll9EnzVR-RZ8mBISUCweC4kB1V0BWlFCCbR7zGiRpthkAcKAUYRvVzanoTFWVihSQwv7PqpSuqn_1UvQE/s640/output_82_1.png)](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhC5BOqiJUOmH8k5g6bu-gRFqKYMYRaUarEjtan58FapMq3WYJfMAdjJYfJ7Qll9EnzVR-RZ8mBISUCweC4kB1V0BWlFCCbR7zGiRpthkAcKAUYRvVzanoTFWVihSQwv7PqpSuqn_1UvQE/s1600/output_82_1.png)

From all the above information the recovery rate is very slow and the
death rate is increasing day by day.  Many of states are strugling to
recover their own citizen. The goodness is India protecting their people
 well compared with china's other neighbours.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
