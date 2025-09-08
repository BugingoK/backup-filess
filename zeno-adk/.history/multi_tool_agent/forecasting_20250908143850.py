import os
from dotenv import load_dotenv
import psycopg

load_dotenv()

def forecast_arima(commodity: str, forecast_period: int) -> dict:
    """
    ARIMA: Use for univariate time series forecasting.
    Output matches the schema of 'meta_data' in the tools table.
    """
    return {
        "forecast_values": [100, 105, 110],
        "confidence_intervals": [[95, 105], [100, 110], [105, 115]],
    }

def forecast_prophet(commodity: str, forecast_period: int, has_seasonality: bool = False, has_holidays: bool = False) -> dict:
    """
    Prophet: Use for univariate, seasonal, and holiday-aware forecasting.
    Output matches the schema of 'meta_data' in the tools table.
    """
    return {
        "forecast_values": [102, 108, 115],
        "confidence_intervals": [[98, 106], [104, 112], [110, 120]],
        "seasonality": has_seasonality,
        "holidays_included": has_holidays,
    }

def forecast_var(variables: list, forecast_period: int) -> dict:
    """
    VAR: Use for multivariate time series forecasting.
    Output matches the schema of 'meta_data' in the tools table.
    """
    return {
        "variables": variables,
        "forecast_values": [[100, 200], [104, 210], [108, 220]],
        "confidence_intervals": [
            [[95, 105], [195, 205]],
            [[100, 108], [205, 215]],
            [[105, 111], [215, 225]]
        ],
    }

def forecast_trade(
    commodity: str = None,
    forecast_period: int = 1,
    variables: list = None,
    has_seasonality: bool = False,
    has_holidays: bool = False,
    user_input: str = ""
) -> dict:
    """
    Main forecasting entry point.
    Decides which model to use based on input, returns output matching the tools table's meta_data schema.
    Only saves run status, tool name, and minimal input/output in the runs table; full output goes in steps.
    """
    try:
        # Decide which tool to call
        if variables and len(variables) > 1:
            tool_name = "forecast_var"
            output = forecast_var(variables, forecast_period)
        elif has_seasonality or has_holidays:
            tool_name = "forecast_prophet"
            output = forecast_prophet(commodity, forecast_period, has_seasonality, has_holidays)
        else:
            tool_name = "forecast_arima"
            output = forecast_arima(commodity, forecast_period)

        # Log the run status only
        conn = psycopg.connect(os.environ["DATABASE_URL"])
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO runs (user_input, final_output, status, started_at) VALUES (%s, %s, %s, NOW()) RETURNING run_id;",
            (user_input, tool_name, "completed")
        )
        run_id = cur.fetchone()[0]

        # Log the step with full output in content
        cur.execute(
            "INSERT INTO steps (run_id, step_order, type, content, created_at) VALUES (%s, %s, %s, %s, NOW());",
            (run_id, 1, "tool_call", {"tool": tool_name, "inputs": locals(), "outputs": output})
        )
        conn.commit()
        cur.close()
        conn.close()

        return {
            "status": "success",
            "tool": tool_name,
            "output": output
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}