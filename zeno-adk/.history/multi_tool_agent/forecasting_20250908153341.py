INFO:     127.0.0.1:55616 - "GET /apps/multi_tool_agent/users/user/sessions/b1888d80-08e4-44ba-b5c6-8864016779ae HTTP/1.1" 200 OK
INFO:     127.0.0.1:55630 - "GET /debug/trace/session/b1888d80-08e4-44ba-b5c6-8864016779ae HTTP/1.1" 200 OK
INFO:     127.0.0.1:55630 - "POST /run_sse HTTP/1.1" 200 OK
2025-09-08 15:32:01,116 - INFO - envs.py:47 - Loaded .env file for multi_tool_agent at /home/student/zeno-adk/multi_tool_agent/.env
2025-09-08 15:32:01,117 - INFO - envs.py:47 - Loaded .env file for multi_tool_agent at /home/student/zeno-adk/multi_tool_agent/.env
2025-09-08 15:32:01,118 - ERROR - adk_web_server.py:1038 - Error in event_generator: 3 validation errors for LlmAgent
sub_agents.0
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function forecast_trade at 0x7f18c907e340>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
sub_agents.1
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function scenario_analysis at 0x7f18c907e980>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
sub_agents.2
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function comparative_analysis at 0x7f18c907eca0>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
Traceback (most recent call last):
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/adk_web_server.py", line 1018, in event_generator
    runner = await self.get_runner_async(req.app_name)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/adk_web_server.py", line 308, in get_runner_async
    root_agent = self.agent_loader.load_agent(app_name)
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/utils/agent_loader.py", line 202, in load_agent
    agent = self._perform_load(agent_name)
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/utils/agent_loader.py", line 175, in _perform_load
    if root_agent := self._load_from_module_or_package(agent_name):
                     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/utils/agent_loader.py", line 95, in _load_from_module_or_package
    raise e
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/utils/agent_loader.py", line 63, in _load_from_module_or_package
    module_candidate = importlib.import_module(agent_name)
  File "/home/student/.local/share/uv/python/cpython-3.13.4-linux-x86_64-gnu/lib/python3.13/importlib/__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 1026, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/student/zeno-adk/multi_tool_agent/__init__.py", line 1, in <module>
    from . import agent
  File "/home/student/zeno-adk/multi_tool_agent/agent.py", line 6, in <module>
    root_agent = Agent(
        name="zeno_root_agent",
    ...<16 lines>...
            ],
    )
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/pydantic/main.py", line 253, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 3 validation errors for LlmAgent
sub_agents.0
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function forecast_trade at 0x7f18c907e340>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
sub_agents.1
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function scenario_analysis at 0x7f18c907e980>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
sub_agents.2
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function comparative_analysis at 0x7f18c907eca0>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
INFO:     127.0.0.1:55630 - "GET /apps/multi_tool_agent/users/user/sessions/b1888d80-08e4-44ba-b5c6-8864016779ae HTTP/1.1" 200 OK
INFO:     127.0.0.1:55616 - "GET /debug/trace/session/b1888d80-08e4-44ba-b5c6-8864016779ae HTTP/1.1" 200 OK
INFO:     127.0.0.1:55616 - "POST /run_sse HTTP/1.1" 200 OK
2025-09-08 15:32:05,211 - INFO - envs.py:47 - Loaded .env file for multi_tool_agent at /home/student/zeno-adk/multi_tool_agent/.env
2025-09-08 15:32:05,211 - INFO - envs.py:47 - Loaded .env file for multi_tool_agent at /home/student/zeno-adk/multi_tool_agent/.env
2025-09-08 15:32:05,212 - ERROR - adk_web_server.py:1038 - Error in event_generator: 3 validation errors for LlmAgent
sub_agents.0
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function forecast_trade at 0x7f18c907e340>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
sub_agents.1
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function scenario_analysis at 0x7f18c907e980>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
sub_agents.2
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function comparative_analysis at 0x7f18c907eca0>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
Traceback (most recent call last):
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/adk_web_server.py", line 1018, in event_generator
    runner = await self.get_runner_async(req.app_name)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/adk_web_server.py", line 308, in get_runner_async
    root_agent = self.agent_loader.load_agent(app_name)
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/utils/agent_loader.py", line 202, in load_agent
    agent = self._perform_load(agent_name)
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/utils/agent_loader.py", line 175, in _perform_load
    if root_agent := self._load_from_module_or_package(agent_name):
                     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/utils/agent_loader.py", line 95, in _load_from_module_or_package
    raise e
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/google/adk/cli/utils/agent_loader.py", line 63, in _load_from_module_or_package
    module_candidate = importlib.import_module(agent_name)
  File "/home/student/.local/share/uv/python/cpython-3.13.4-linux-x86_64-gnu/lib/python3.13/importlib/__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 1026, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/student/zeno-adk/multi_tool_agent/__init__.py", line 1, in <module>
    from . import agent
  File "/home/student/zeno-adk/multi_tool_agent/agent.py", line 6, in <module>
    root_agent = Agent(
        name="zeno_root_agent",
    ...<16 lines>...
            ],
    )
  File "/home/student/zeno-adk/zenoenv/lib/python3.13/site-packages/pydantic/main.py", line 253, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 3 validation errors for LlmAgent
sub_agents.0
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function forecast_trade at 0x7f18c907e340>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
sub_agents.1
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function scenario_analysis at 0x7f18c907e980>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
sub_agents.2
  Input should be a valid dictionary or instance of BaseAgent [type=model_type, input_value=<function comparative_analysis at 0x7f18c907eca0>, input_type=function]
    For further information visit https://errors.pydantic.dev/2.11/v/model_type
INFO:     127.0.0.1:55616 - "GET /apps/multi_tool_agent/users/user/sessions/b1888d80-08e4-44ba-b5c6-8864016779ae HTTP/1.1" 200 OK
INFO:     127.0.0.1:55630 - "GET /debug/trace/session/b1888d80-08e4-44ba-b5c6-8864016779ae HTTP/1.1" 200 OK
