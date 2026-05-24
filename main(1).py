from flask import Flask, render_template, request
from datetime import datetime
from collections import Counter
a = []
app = Flask("__main__")

@app.route('/', methods=["GET", "POST"])
def main():
    if request.method == "POST":
        text = request.form["search_all"]
        if len(text) > 1000:
            text = text[:1000]
        if text:
            a.append(text)

        ls = dict()
        for item in a:
            ls[item] = ls.get(item, 0) + 1
        most_frequent_word = max(ls, key=ls.get) if ls else None


        times_list = []
        for item in a:
            try:
                dt = datetime.strptime(item, "%Y-%m-%d %H:%M:%S")
                time_str = dt.strftime("%H:%M")
                times_list.append(time_str)
            except ValueError:
                pass
        time_counter = Counter(times_list)
        if time_counter:
            most_frequent_time, most_frequent_count = time_counter.most_common(1)[0]
        else:
            most_frequent_time, most_frequent_count = None, 0
        return render_template("main.html", a=a, ls=ls, most_frequent_word=most_frequent_word,
                                     most_time=most_frequent_time, most_count=most_frequent_count)
    return render_template("main.html", a=a)

app.run(debug=True)