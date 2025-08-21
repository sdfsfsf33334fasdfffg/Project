from sqlalchemy import text

def fetch_years(s):
    query = """
    SELECT DISTINCT year
    FROM populations
    ORDER BY 1 DESC
    """

    rows = s.execute(text(query))

    return rows