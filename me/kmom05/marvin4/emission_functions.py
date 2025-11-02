"""functions"""
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from emission_data import country_data,emission_2005, emission_1990 ,emission_2017

def search_country(search_word):
    """accepts a string as an argument, finds all countries that match the search term, and returns them in a list."""
    search_word = search_word.upper()
    matched_countries = []
    for country in country_data:
        if search_word in country.upper():
            matched_countries.append(country)
    if len(matched_countries) == 0:
        raise ValueError
    return matched_countries

def get_country_year_data_megaton(country, year):
    """Takes two arguments. Returns how much emissions a country made in a specific year."""
    country = search_country(country)
    years = [2005, 1990, 2017]
    if year not in years:
        raise ValueError
    countrydata = country_data.get(country[0])
    country_id = countrydata.get('id')
    if year == 1990:
        emission = emission_1990.get(country_id)
    elif year == 2005:
        emission = emission_2005.get(country_id)
    elif year == 2017:
        emission = emission_2017.get(country_id)

    result = emission * 1000000
    return result


def get_country_change_for_years(country, year1, year2):
    """Takes three arguments. Calculates and returns the difference for a country's emissions between two years."""
    emission_years1 = get_country_year_data_megaton(country, year1)
    emission_years2 = get_country_year_data_megaton(country, year2)
    the_difference = ((emission_years2 - emission_years1) /emission_years1) * 100
    result = round(the_difference, 2)
    return result



def get_country_data(country_name):
    """accepts a string as argument which is the name of the country. builds up a dictionary with data and returns."""
    year1990 = 1990
    year2005 = 2005
    year2017 = 2017

    data ={}
    name = search_country(country_name)
    country = country_data.get(name[0])
    population = country.get('population')
    try:
        pop90 = population[0]
        pop05 = population[1]
        pop17 = population[2]
    except IndexError:
        pop90= None
        pop05= None
        pop17= None
    country1990 = get_country_year_data_megaton(country_name,year1990)
    country2005 = get_country_year_data_megaton(country_name,year2005)
    country2017 = get_country_year_data_megaton(country_name,year2017)
    emission_90_05 = get_country_change_for_years(country_name,year1990, year2005)
    emission_05_17 = get_country_change_for_years(country_name,year2005,year2017)
    data = {'name': name[-1],
            year1990: {'emission': country1990, 'population': pop90},
            year2005: {'emission': country2005, 'population': pop05},
            year2017: {'emission': country2017, 'population': pop17},
            'emission_change': (emission_90_05, emission_05_17)}

    return data

def print_country_data(data, human = False ):
    """ Takes a dictionary with data about a country as an argument and prints it."""
    if human is True :
        all_data=get_country_data(data)
    if human is False:
        all_data = data
    country = all_data.get('name')
    year1990 = all_data.get(1990)
    year2005 = all_data.get(2005)
    year2017 = all_data.get(2017)
    emission_change = all_data.get('emission_change')

    pop90 = year1990.get('population')
    pop05 = year2005.get('population')
    pop17 = year2017.get('population')

    if pop90 is None:
        pop90= "Missing population data!"
    if pop05 is None:
        pop05= "Missing population data!"
    if pop17 is None:
        pop17= "Missing population data!"

    print(f'''
{country}
Emission          - 1990: {year1990.get("emission")}    2005: {year2005.get("emission")}        2017: {year2017.get("emission")}
Emission change   -   1990-2005: {(emission_change[0]) }%      2005-2017: {(emission_change[1]) }%
Population        - 1990: {pop90}       2005: {pop05}    2017: {pop17}''')
