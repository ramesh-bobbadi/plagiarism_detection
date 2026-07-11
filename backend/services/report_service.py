"""
report_service.py
"""

import json
import os
from config import REPORT_FOLDER


class ReportService:

    @staticmethod
    def generate(data):

        report_path = os.path.join(
            REPORT_FOLDER,
            "analysis_report.json"
        )

        with open(report_path, "w") as f:
            json.dump(data, f, indent=4)

        return report_path