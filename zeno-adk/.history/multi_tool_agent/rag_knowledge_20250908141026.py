import os
from dotenv import load_dotenv
import psycopg
from .forecasting_tools import FORECASTING_TOOLS

load_dotenv()

def forecast_arima(commodity: str, forecast_period: int) -> dict:
    # Placeholder for ARIMA model
    return {
        "model": "arima",
        "forecast_values": [100, 110, 120],
        "confidence_intervals": [[95, 105], [105, 115], [115, 125]],
        "note": "Stub ARIMA output."
    }

def forecast_prophet(commodity: str, forecast_period: int) -> dict:
    # Placeholder for Prophet model
    return {
        "model": "prophet",
        "forecast_values": [102, 112, 125],
        "trend": [101, 111, 123],
        "seasonality": [1, 1, 2],
        "confidence_intervals": [[98, 106], [108, 116], [120, 130]],
        "note": "Stub Prophet output."
    }

def forecast_ml_model(commodity: str, forecast_period: int) -> dict:
    # Placeholder for ML model
    return {
        "model": "ml_model",
        "forecast_values": [105, 118, 135],
        "feature_importances": {"rainfall": 0.7, "price": 0.2, "export_policy": 0.1},
        "confidence_intervals": [[101, 109], [113, 123], [130, 140]],
        "note": "Stub ML model output."
    }
    
def forecast_trade(commodity: str, years: int, method: str = "arima") -> dict:
    """
    Route to the appropriate forecasting tool based on method.
    Log the run and step in DB.
    """
    try:
        conn = psycopg.connect(os.environ["DATABASE_URL"])
        cur = conn.cursor()

        # Choose model/tool
        if method == "arima":
            result = forecast_arima(commodity, years)
        elif method == "prophet":
            result = forecast_prophet(commodity, years)
        elif method == "ml_model":
            result = forecast_ml_model(commodity, years)
        else:
            return {"status": "error", "error": f"Unknown forecasting method '{method}'."}

        # Log the run
        cur.execute(
            "INSERT INTO runs (user_input, final_output, status, started_at) VALUES (%s, %s, %s, NOW()) RETURNING run_id;",
            (f"Forecast {commodity} for {years} years with {method}", str(result), "completed"),
        )
        run_id = cur.fetchone()[0]
        # Log the step
        cur.execute(
            "INSERT INTO steps (run_id, step_order, type, content, created_at) VALUES (%s, %s, %s, %s, NOW());",
            (run_id, 1, "tool_call", {"tool": method, "inputs": {"commodity": commodity, "years": years}, "outputs": result}),
        )
        conn.commit()
        cur.close()
        conn.close()

        return {
            "status": "success",
            "method": method,
            "forecast": result,
            "note": "Forecasting logic is a placeholder. Replace with actual model integration."
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}