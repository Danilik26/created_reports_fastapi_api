import os
import asyncio
from uuid import UUID
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4



class PDFGenerator:
    def __init__(self, storage_dir: str = "reports/pdf"):
        self.storage_dir = storage_dir
        if not os.path.exists(self.storage_dir):
            os.makedirs(self.storage_dir)
    
    def _draw_content(self, c: canvas.Canvas, report_id: UUID, data: dict):
        wigth, height = A4
        c.setFont("Helvetica-Bold", 16.0)
        c.drawString(100.0, float(height - 100), f"Official Report #{report_id}")

        c.setFont("Helvetica", 12)
        c.drawString(100.0, float(height - 130), f"Type: {data.get('type', 'General')}")
        c.line(100.0, float(height - 140), 500.0, float(height - 140))

        y = height - 170
        for key, val in data.items():
            c.drawString(100.0, float(y), f"{key}: {val}")
            y -= 20
        c.save()

    async def generate(self, report_id: UUID, data: dict) -> str:
        file_name = f"report_{report_id}.pdf"
        file_path = os.path.join(self.storage_dir, file_name)

        def synk_task():
            c = canvas.Canvas(file_path, pagesize = A4)
            self._draw_content(c, report_id, data)
            return file_path
        return await asyncio.to_thread(synk_task)