import os
from contextlib import closing

import pymysql
from pymysql.cursors import DictCursor
from dotenv import load_dotenv

load_dotenv()

SEARCH_FIELDS = {
    "file_name": "파일명",
    "sales_doc_no": "발주번호",
}

FIELD_LABELS = {
    "main_order_no": "발주번호상세",
    "bottom_done_date": "밑판작업일",
    "side_done_date": "옆판작업일",
    "frame_done_date": "하조완료일",
    "input_date": "요청일",
    "product_info": "오더명",
    "description": "상품명",
}

DISPLAY_FIELDS = list(FIELD_LABELS.keys())
TABLE_NAME = "po_all_in_one"


def get_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "baeiktae"),
        password=os.getenv("DB_PASSWORD", "Dnflskfk1!"),
        database=os.getenv("DB_NAME", "baeiktae"),
        charset="utf8mb4",
        cursorclass=DictCursor,
        autocommit=False,
        connect_timeout=5,
    )


def test_connection():
    with closing(get_connection()) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT DATABASE() AS db_name, NOW() AS server_time")
            return cursor.fetchone()


def count_search_results(keyword: str, search_field: str) -> int:
    sql = f"""
        SELECT COUNT(*) AS count_value
        FROM {TABLE_NAME}
        WHERE {search_field} LIKE %s
    """
    with closing(get_connection()) as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, (f"%{keyword}%",))
            row = cursor.fetchone()
            return row["count_value"] if row else 0


def search_orders(keyword: str, search_field: str, page_number: int, page_size: int):
    offset = (page_number - 1) * page_size
    field_list = ", ".join(DISPLAY_FIELDS)
    sql = f"""
        SELECT {field_list}
        FROM {TABLE_NAME}
        WHERE {search_field} LIKE %s
        ORDER BY input_date DESC, main_order_no DESC
        LIMIT %s OFFSET %s
    """
    with closing(get_connection()) as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, (f"%{keyword}%", page_size, offset))
            return cursor.fetchall()


def find_boxes_by_sales_doc_no(keyword: str):
    sql = f"""
        SELECT DISTINCT box_no
        FROM {TABLE_NAME}
        WHERE sales_doc_no LIKE %s
          AND box_no IS NOT NULL
          AND box_no <> ''
        ORDER BY box_no
    """
    with closing(get_connection()) as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, (f"%{keyword}%",))
            return cursor.fetchall()


def update_work_dates(
    sales_doc_no: str,
    box_no: str,
    side_done_date: str | None,
    bottom_done_date: str | None,
    frame_done_date: str | None,
) -> int:
    updates = []
    values = []

    if side_done_date:
        updates.append("side_done_date = %s")
        values.append(side_done_date)
    if bottom_done_date:
        updates.append("bottom_done_date = %s")
        values.append(bottom_done_date)
    if frame_done_date:
        updates.append("frame_done_date = %s")
        values.append(frame_done_date)

    if not updates:
        return 0

    sql = f"""
        UPDATE {TABLE_NAME}
        SET {", ".join(updates)}
        WHERE sales_doc_no LIKE %s
          AND box_no = %s
    """
    values.extend([f"%{sales_doc_no}%", box_no])

    with closing(get_connection()) as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, values)
            conn.commit()
            return cursor.rowcount
