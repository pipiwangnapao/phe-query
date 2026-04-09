#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
苯丙氨酸含量查询应用
支持从 Excel 数据库查询，不存在时使用 DeepSeek AI 查询
"""

from flask import Flask, render_template, request, jsonify
from openpyxl import load_workbook
import os
from openai import OpenAI
from dotenv import load_dotenv
import re

# 加载环境变量
load_dotenv()

app = Flask(__name__)

# Excel 文件路径（优先使用项目目录中的文件）
EXCEL_PATH = os.path.join(os.path.dirname(__file__), 'food_data.xlsx')
if not os.path.exists(EXCEL_PATH):
    # 本地开发时的备用路径
    EXCEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'mi', '❤食物氨基酸合量❤_副本.xlsx')

# DeepSeek API 配置
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY', '')
DEEPSEEK_BASE_URL = 'https://api.deepseek.com'

# 全局变量存储食物数据
food_data = []

def load_excel_data():
    """加载 Excel 数据到内存"""
    global food_data
    food_data = []

    try:
        print(f"正在加载 Excel 文件: {EXCEL_PATH}")
        wb = load_workbook(EXCEL_PATH)
        ws = wb.active

        # 从第6行开始读取数据（前5行是表头）
        for row in range(6, ws.max_row + 1):
            code = ws.cell(row, 1).value
            name = ws.cell(row, 2).value
            phe_value = ws.cell(row, 3).value

            # 跳过空行和分类行
            if name and phe_value and isinstance(phe_value, (int, float)):
                food_data.append({
                    'code': code if code else '',
                    'name': str(name).strip(),
                    'phe': float(phe_value)
                })

        print(f"成功加载 {len(food_data)} 条食物数据")
        return True
    except Exception as e:
        print(f"加载 Excel 数据失败: {e}")
        return False

def search_in_excel(query):
    """在 Excel 数据中搜索食物"""
    query = query.strip().lower()
    results = []

    for item in food_data:
        name_lower = item['name'].lower()
        # 模糊匹配
        if query in name_lower or name_lower in query:
            results.append(item)

    return results

def query_ai(food_name):
    """使用 DeepSeek AI 查询食物的苯丙氨酸含量"""
    if not DEEPSEEK_API_KEY:
        return {
            'success': False,
            'error': '未配置 DeepSeek API Key',
            'message': '请在 .env 文件中配置 DEEPSEEK_API_KEY'
        }

    try:
        client = OpenAI(
            api_key=DEEPSEEK_API_KEY,
            base_url=DEEPSEEK_BASE_URL
        )

        prompt = f"""请查询"{food_name}"的苯丙氨酸含量。

要求：
1. 如果找到可靠数据，请给出每100克可食部分的苯丙氨酸含量（单位：毫克）
2. 如果有多个来源，请给出平均值或常见值
3. 请说明数据来源的可靠性
4. 如果完全没有数据，请明确说明

请用以下格式回答：
食物名称：[名称]
苯丙氨酸含量：[数值] mg/100g
数据来源：[来源说明]
可靠性：[高/中/低/无数据]
备注：[其他说明]"""

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一个营养学专家，专门提供食物营养成分数据。请基于可靠的营养学数据库回答问题。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=500
        )

        ai_response = response.choices[0].message.content

        # 尝试从 AI 回答中提取数值
        phe_value = None
        match = re.search(r'苯丙氨酸含量[：:]\s*(\d+(?:\.\d+)?)\s*(?:mg|毫克)', ai_response)
        if match:
            phe_value = float(match.group(1))

        return {
            'success': True,
            'source': 'AI',
            'food_name': food_name,
            'phe': phe_value,
            'ai_response': ai_response,
            'message': 'AI 查询结果（仅供参考）'
        }

    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'message': f'AI 查询失败: {str(e)}'
        }

@app.route('/')
def index():
    """首页"""
    return render_template('index.html')

@app.route('/api/query', methods=['POST'])
def query():
    """查询接口"""
    data = request.get_json()
    food_name = data.get('food_name', '').strip()

    if not food_name:
        return jsonify({
            'success': False,
            'error': '请输入食物名称'
        })

    # 先在 Excel 数据中搜索
    excel_results = search_in_excel(food_name)

    if excel_results:
        # 找到数据
        return jsonify({
            'success': True,
            'source': 'database',
            'query': food_name,
            'results': excel_results,
            'count': len(excel_results)
        })
    else:
        # 未找到，使用 AI 查询
        ai_result = query_ai(food_name)
        return jsonify(ai_result)

@app.route('/api/stats', methods=['GET'])
def stats():
    """统计信息"""
    return jsonify({
        'total_foods': len(food_data),
        'data_loaded': len(food_data) > 0
    })

# 启动时加载数据（无论是直接运行还是通过 gunicorn）
load_excel_data()

if __name__ == '__main__':
    # 从环境变量读取端口（用于云平台部署）
    port = int(os.getenv('PORT', 5001))
    debug = os.getenv('FLASK_ENV') != 'production'

    print("\n" + "="*60)
    print("苯丙氨酸查询服务已启动")
    print("="*60)
    print(f"数据库包含 {len(food_data)} 种食物")
    print(f"运行端口: {port}")
    if debug:
        print("访问地址: http://localhost:5001")
        print("手机访问: http://[你的电脑IP]:5001")
    print("="*60 + "\n")

    app.run(host='0.0.0.0', port=port, debug=debug)
