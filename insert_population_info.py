from sqlalchemy import text

def insert_population_info(s, data):
    query = """
    INSERT INTO populations(region_id, year, population, S, god, Dppl, economy_dam)
    VALUES (:rid, :y, :p, :s, :g, :d, :ecd)
    """

    s.execute(text(query), {
        "rid": data['region_id'],
        "y": data['year'],
        "p": data['population'],
        "s": data["S"],
        "g": data["god"],
        "d": data["Dppl"],
        "ecd": data["economy_dam"]
    })
    s.commit()