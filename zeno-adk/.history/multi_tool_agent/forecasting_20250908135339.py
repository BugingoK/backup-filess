import os
from dotenv import load_dotenv
import psycopg

# Load environment variables from .env file
load_dotenv()

def forecast_trade(commodity: str, years: int) -> dict:
    """Query forecast data directly from PostgreSQL with pgvector."""
    try:
        # Connect using the DATABASE_URL from .env
        conn = psycopg.connect(os.environ["DATABASE_URL"])
        cur = conn.cursor()
        # Example: Query your forecast table by commodity and years
        query = """
        SELECT forecast_value, confidence_interval
        FROM forecasts
        WHERE commodity = %s AND years = %s
        """
        cur.execute(query, (commodity, years))
        result = cur.fetchone()
        cur.close()
        conn.close()
        if result:
            return {
                "status": "success",
                "forecast": {
                    "value": result[0],
                    "confidence_interval": result[1]
                }
            }
        else:
            return {"status": "error", "error": "No forecast data found"}
    except Exception as e:
        return {"status": "error", "error": str(e)}