from PySide6 import QtCharts

def create_bar_chart(rows, regions):
    data_by_regions = {}
    
    years = set()
    for row in rows:
        items = data_by_regions.setdefault(row.region_id, {})
        items[row.year] = row.population
        years.add(row.year)

    years = sorted(years)
    print('YEARS:', years)

    series = QtCharts.QHorizontalStackedBarSeries()
    series.setLabelsPrecision(20)
    series.setLabelsFormat("@value")

    # Словарь для хранения сумм и количества значений для среднего
    population_sums = {region_id: 0 for region_id in data_by_regions}
    population_counts = {region_id: 0 for region_id in data_by_regions}

    for region_id, region_info in data_by_regions.items():
        region = regions[region_id]
        bar_set = QtCharts.QBarSet(region.title)
        for year in years:
            value = region_info.get(year, 0)
            bar_set.append(value) 
            # Суммируем значения для расчета среднего
            population_sums[region_id] += value
            if value > 0:
                population_counts[region_id] += 1
        
        bar_set.setLabelColor("#000")
        series.append(bar_set)

    series.setLabelsVisible(True)

    chart = QtCharts.QChart()
    chart.addSeries(series)

    chart.createDefaultAxes()
    
    axis = QtCharts.QBarCategoryAxis()
    axis.append([str(i) for i in years])
    series.attachAxis(axis)
    chart.setAxisY(axis)
    chart.axisX().setTitleText("Среденее кол-во пожаров")
    chart.axisX().setLabelFormat("%i")
    chart.setAnimationOptions(QtCharts.QChart.AnimationOption.SeriesAnimations)

    # Вычисление и вывод среднего значения для каждого региона
    for region_id in data_by_regions:
        if population_counts[region_id] > 0:
            average_population = population_sums[region_id] / population_counts[region_id]
            print(f'Average population for {regions[region_id].title}: {average_population:.2f}')
        else:
            print(f'No data available for {regions[region_id].title}')

    return chart