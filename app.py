import csv
import matplotlib.pyplot as plt
from flask import Flask, render_template
import os

app = Flask(__name__)

def read_co2_data():
    co2_levels = []
    dates = []
    
    try:
        with open('CO2.csv', 'r') as f:
            reader = csv.reader(f)
            next(reader)
            
            for row in reader:
                try:
                    dates.append(row[0])
                    co2_levels.append(float(row[1]))
                except ValueError:
                    continue
    except FileNotFoundError:
        print("CSV file not found.")

    return dates, co2_levels

def generate_co2_graph(dates, co2_levels):
    if not dates or not co2_levels:
        return None

    plt.figure(figsize=(8, 4))
    plt.plot(dates, co2_levels, marker='o', linestyle='-', color='r', label="CO2 līmenis")
    plt.axhline(y=2000, color='b', linestyle='--', label="Krītitskais līmenis (2000 ppm)")
    plt.axhline(y=1000, color='b', linestyle='--', label="Jāatver logu")
    plt.xlabel("Datums")
    plt.ylabel("CO2 līmenis (ppm)")
    plt.title("CO2 līmenis pēc laika")
    plt.legend()
    plt.xticks(rotation=45)
    
    graph_path = "static/co2_graph.png"
    plt.savefig(graph_path, bbox_inches='tight')
    plt.close()
    
    return graph_path

@app.route("/")
def main():
    dates, co2_levels = read_co2_data()
    graph_path = generate_co2_graph(dates, co2_levels)
    
    if co2_levels:
        latest_co2 = co2_levels[-1]

    if latest_co2 > 1000:
        status = "Atveriet logu!"
    else:
        status = "Gaiss ir tīrs!"

    if latest_co2 > 1000:
        color_class = "red-bg"
    else:
        color_class = "green-bg"

    
    history = []
    for i in range(len(dates)):  
        history.append({"day": dates[i], "co2": co2_levels[i]})


    return render_template("index.html", latest_co2=latest_co2, status=status, color_class=color_class, history=history, graph_path=graph_path)

if __name__ == "__main__":
    app.run(debug=True)
