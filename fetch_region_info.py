from sqlalchemy import text

def fetch_region_info(s):
    query = """
    SELECT *
    FROM regions
    """

    rows = s.execute(text(query))

    return rows