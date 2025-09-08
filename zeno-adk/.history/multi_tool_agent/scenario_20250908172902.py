import os
import json
from dotenv import load_dotenv
import psycopg

load_dotenv()

def scenario_analysis(
    commodity: str,
    country: str,
    scenario_type: str,
    scenario_value: float = 0.0,
    years: int = 1,
    user_input: str = ""
) -> dict:
    conn = None
    cur = None
    run_id = None
    try:
        conn = psycopg.connect(os.environ["DATABASE_URL"])
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO runs (user_input, final_output, status, started_at) VALUES (%s, %s, %s, NOW()) RETURNING run_id;",
            (user_input, None, "pending")
        )
        run_id = cur.fetchone()[0]
        conn.commit()
        cur.execute("UPDATE runs SET status=%s WHERE run_id=%s;", ("running", run_id))
        conn.commit()
        simulated_impact = {
            "base_forecast": [100, 105, 110],
            "scenario_forecast": [90, 98, 102],
            "impact_percent_change": [-10, -6.7, -7.3]
        }
        tool_name = "scenario_analysis"
        cur.execute(
            "UPDATE runs SET final_output=%s, status=%s, completed_at=NOW() WHERE run_id=%s;",
            (tool_name, "completed", run_id)
        )
        step_content = {
            "tool": tool_name,
            "inputs": {
                "commodity": commodity,
                "country": country,
                "scenario_type": scenario_type,
                "scenario_value": scenario_value,
                "years": years
            },
            "outputs": simulated_impact
        }
        cur.execute(
            "INSERT INTO steps (run_id, step_order, type, content, created_at) VALUES (%s, %s, %s, %s, NOW());",
            (run_id, 1, "tool_call", json.dumps(step_content))
        )
        conn.commit()
        return {
            "status": "success",
            "tool": tool_name,
            "output": simulated_impact
        }
    except Exception as e:
        if run_id and cur:
            cur.execute(
                "UPDATE runs SET status=%s, final_output=%s, completed_at=NOW() WHERE run_id=%s;",
                ("failed", str(e), run_id)
            )
            conn.commit()
        return {"status": "error", "error": str(e)}
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()