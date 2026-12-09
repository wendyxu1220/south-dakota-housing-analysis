print("Wendy Xu's code...")
import pandas
SDTenYearEndDF = pandas.read_csv("SD_TenYearEnd_WendyXu.csv")

SDYearEndDatesSeries = SDTenYearEndDF["AvgHomeValue"]
print("\nYear End Averages:")
print(SDYearEndDatesSeries)

print()
print("Third year:")
thirdYearValue = SDYearEndDatesSeries.iloc[2]
print(thirdYearValue)

print()
print("Sixth year:")
sixthYearValue = SDYearEndDatesSeries.iloc[5]
print(sixthYearValue)

print()
print("Ninth year:")
ninthYearValue = SDYearEndDatesSeries.iloc[8]
print(ninthYearValue)

print()
print("Relabel rows...")
SDTenYearEndDF.index = ["SDyearEnd2016", "SDyearEnd2017", "SDyearEnd2018", "SDyearEnd2019", "SDyearEnd2020", "SDyearEnd2021", "SDyearEnd2022", "SDyearEnd2023", "SDyearEnd2024", "SDyearEnd2025"]
print(SDTenYearEndDF)

print()
print("First row:")
firstRowSeries = SDTenYearEndDF.loc["SDyearEnd2016"]
print(firstRowSeries)

print()
print("Fifth row:")
fifthRowSeries = SDTenYearEndDF.loc["SDyearEnd2020"]
print(fifthRowSeries)

print()
print("Last row:")
lastRowSeries = SDTenYearEndDF.loc["SDyearEnd2025"]
print(lastRowSeries)
