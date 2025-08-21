from PySide6 import QtCharts

def create_bar_chart2(rows, regions):
    data_by_regions = {}
    
    years = set()
    for row in rows:
        items = data_by_regions.setdefault(row.region_id, {})
        items[row.year] = row.economy_dam
        years.add(row.year)

    years = sorted(years)
    print('YEARS:', years)

    series = QtCharts.QHorizontalStackedBarSeries()
    series.setLabelsPrecision(20)
    series.setLabelsFormat("@value")

    for region_id, region_info in data_by_regions.items():
        region = regions[region_id]
        bar_set = QtCharts.QBarSet(region.title)
        for year in years:
            value = region_info.get(year, 0)
            bar_set.append(value) 
        bar_set.setLabelColor("#000")
        series.append(bar_set)

    series.setLabelsVisible(True)
    # series.setLabelsPosition(QtCharts.QAbstractBarSeries.LabelsPosition.LabelsCenter)

    chart2 = QtCharts.QChart()
    chart2.addSeries(series)

    chart2.createDefaultAxes()
    
    axis = QtCharts.QBarCategoryAxis()
    axis.append([str(i) for i in years])
    series.attachAxis(axis)
    chart2.setAxisY(axis)
    chart2.axisX().setTitleText("Среденяя площадь пожаров")

    chart2.axisX().setLabelFormat("%i")
    chart2.setAnimationOptions(QtCharts.QChart.AnimationOption.SeriesAnimations)

    return chart2