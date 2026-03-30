import json

stats_file = "logs/stats.json"

total_data = 0
forwarded_data = 0
saved_data = 0


def update_stats(size, forwarded):

    global total_data, forwarded_data, saved_data

    total_data += size

    if forwarded:
        forwarded_data += size
    else:
        saved_data += size

    save_stats()


def save_stats():

    data = {
        "total": total_data,
        "forwarded": forwarded_data,
        "saved": saved_data
    }

    with open(stats_file, "w") as f:
        json.dump(data, f)


def load_stats():

    try:
        with open(stats_file) as f:
            return json.load(f)
    except:
        return {"total": 0, "forwarded": 0, "saved": 0}