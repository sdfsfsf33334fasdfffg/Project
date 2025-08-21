from sqlalchemy import text

def delete_population_info(s, data):
    query = """
    DELETE 
    FROM populations 
    WHERE id = :id
    """

    s.execute(text(query), {"id": data.id})
    s.commit()