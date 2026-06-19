import json
import time
import pyautogui
from openai import OpenAI

client = OpenAI()

# LLM에게 알려줄 도구 스키마
GUI_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "click",
            "description": "화면의 지정 좌표를 클릭합니다.",
            "parameters": {
                "type": "object",
                "properties": {
                    "x": {"type": "integer", "description": "X 좌표"},
                    "y": {"type": "integer", "description": "Y 좌표"},
                },
                "required": ["x", "y"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "type_text",
            "description": "현재 포커스된 입력창에 텍스트를 입력합니다.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "입력할 텍스트"},
                },
                "required": ["text"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "hotkey",
            "description": "단축키를 입력합니다. 예: ctrl+t, enter",
            "parameters": {
                "type": "object",
                "properties": {
                    "keys": {"type": "string", "description": "'+' 구분 키 조합"},
                },
                "required": ["keys"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "wait",
            "description": "지정 시간(초)만큼 대기합니다.",
            "parameters": {
                "type": "object",
                "properties": {
                    "seconds": {"type": "number", "description": "대기 시간(초)"},
                },
                "required": ["seconds"],
            },
        },
    },
]
