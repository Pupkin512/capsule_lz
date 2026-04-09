from Play_station import Play_station

if __name__ == "__main__":
    file_name = "playstation_players.csv"  
    stats = Play_station(file_name)
    stats.plot_country_distribution()