import os
import json
from dotenv import load_dotenv
import psycopg

load_dotenv()

def comparative_analysis(
    commodity: str,
    country_a: str,
    country_b: str,
    metric: str = "export_volume",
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
        comparison_result = {
            "country_a": {
                "values": [100, 110, 120]
            },
            "country_b": {
                "values": [95, 105, 118]
            },
            "difference": [5, 5, 2]
        }
        tool_name = "comparative_analysis"
        cur.execute(
            "UPDATE runs SET final_output=%s, status=%s, completed_at=NOW() WHERE run_id=%s;",
            (tool_name, "completed", run_id)
        )
        step_content = {
            "tool": tool_name,
            "inputs": {
                "commodity": commodity,
                "country_a": country_a,
                "country_b": country_b,
                "metric": metric,
                "years": years
            },
            "outputs": comparison_result
        }
        cur.execute(
            "INSERT INTO steps (run_id, step_order, type, content, created_at) VALUES (%s, %s, %s, %s, NOW());",
            (run_id, 1, "tool_call", json.dumps(step_content))
        )
        conn.commit()
        return {
            "status": "success",
            "tool": tool_name,
            "output": comparison_result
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