import os
from math import ceil

from flask import Flask, flash, jsonify, redirect, render_template, request, url_for
from dotenv import load_dotenv

from db import (
    FIELD_LABELS,
    SEARCH_FIELDS,
    count_search_results,
    find_boxes_by_sales_doc_no,
    get_pending_status_summary,
    search_orders,
    test_connection,
    update_work_dates,
)

load_dotenv()


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY", "simple-mobile-marida-app")

    @app.context_processor
    def inject_globals():
        return {
            "search_fields": SEARCH_FIELDS,
            "field_labels": FIELD_LABELS,
        }

    @app.route("/")
    def home():
        return redirect(url_for("search_page"))

    @app.route("/health/db")
    def db_health():
        try:
            result = test_connection()
            return jsonify(
                {
                    "ok": True,
                    "message": "DB connection successful",
                    "host": os.getenv("DB_HOST", "localhost"),
                    "port": int(os.getenv("DB_PORT", "3306")),
                    "database": result["db_name"] if result else os.getenv("DB_NAME", "baeiktae"),
                    "server_time": str(result["server_time"]) if result else None,
                }
            )
        except Exception as exc:
            return (
                jsonify(
                    {
                        "ok": False,
                        "message": str(exc),
                        "host": os.getenv("DB_HOST", "localhost"),
                        "port": int(os.getenv("DB_PORT", "3306")),
                        "database": os.getenv("DB_NAME", "baeiktae"),
                    }
                ),
                500,
            )

    @app.route("/search")
    def search_page():
        keyword = request.args.get("keyword", "").strip()
        search_field = request.args.get("field", "sales_doc_no").strip()
        page = request.args.get("page", "1").strip()

        try:
            page_number = max(int(page), 1)
        except ValueError:
            page_number = 1

        if search_field not in SEARCH_FIELDS:
            search_field = "sales_doc_no"

        page_size = 10
        rows = []
        total_count = 0

        if keyword:
            total_count = count_search_results(keyword, search_field)
            rows = search_orders(keyword, search_field, page_number, page_size)

        total_pages = max(ceil(total_count / page_size), 1) if keyword else 1

        return render_template(
            "search.html",
            keyword=keyword,
            search_field=search_field,
            rows=rows,
            page_number=page_number,
            total_count=total_count,
            total_pages=total_pages,
        )

    @app.route("/work", methods=["GET", "POST"])
    def work_page():
        keyword = request.values.get("sales_doc_no", "").strip()
        selected_box_no = request.values.get("box_no", "").strip()
        matches = []

        if keyword:
            matches = find_boxes_by_sales_doc_no(keyword)

        if request.method == "POST":
            side_done_date = request.form.get("side_done_date", "").strip() or None
            bottom_done_date = request.form.get("bottom_done_date", "").strip() or None
            frame_done_date = request.form.get("frame_done_date", "").strip() or None

            if not keyword:
                flash("발주번호를 먼저 입력해 주세요.", "error")
            elif not selected_box_no:
                flash("수정할 BOX 번호를 선택해 주세요.", "error")
            elif not any([side_done_date, bottom_done_date, frame_done_date]):
                flash("등록할 날짜를 하나 이상 입력해 주세요.", "error")
            else:
                updated_rows = update_work_dates(
                    sales_doc_no=keyword,
                    box_no=selected_box_no,
                    side_done_date=side_done_date,
                    bottom_done_date=bottom_done_date,
                    frame_done_date=frame_done_date,
                )
                if updated_rows:
                    flash("작업일이 저장되었습니다.", "success")
                    return redirect(
                        url_for(
                            "work_page",
                            sales_doc_no=keyword,
                            box_no=selected_box_no,
                        )
                    )
                flash("수정된 데이터가 없습니다. 발주번호와 BOX 번호를 확인해 주세요.", "error")

        return render_template(
            "work.html",
            sales_doc_no=keyword,
            selected_box_no=selected_box_no,
            matches=matches,
        )

    @app.route("/summary")
    def summary_page():
        summary = get_pending_status_summary()
        return render_template("summary.html", summary=summary)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host=os.getenv("APP_HOST", "0.0.0.0"),
        port=int(os.getenv("APP_PORT", "5004")),
        debug=os.getenv("FLASK_DEBUG", "true").lower() == "true",
    )
