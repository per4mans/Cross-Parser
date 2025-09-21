import os
import pandas as pd

class ExcelService:
    def __init__(self, excel_path: str):
        self.excel_path = excel_path
        self.buffer = []
        self.buffer_size = 5
        self.file_exists = os.path.exists(excel_path)
        
        if not self.file_exists:
            pd.DataFrame(columns=[
                "ID в компании", 
                "Название модели", 
                "ID товара"
            ]).to_excel(excel_path, index=False)
            self.file_exists = True

    @staticmethod
    def ask_starting_row() -> int:
        try:
            start = input("Введите номер строки для начала (1 для первой строки): ")
            return max(0, int(start) - 1 if start.strip() else 0)
        except ValueError:
            print("Некорректный ввод. Начинаем с начала.")
            return 0

    async def parse_excel(self, excel_path: str) -> list[dict]:
        df = pd.read_excel(excel_path)
        return df.to_dict("records")

    async def add_data(self, data: dict):
        self.buffer.append(data)
        if len(self.buffer) >= self.buffer_size:
            await self._flush_buffer()

    async def _flush_buffer(self):
        if not self.buffer:
            return
            
        df = pd.DataFrame(self.buffer)
        
        if self.file_exists:
            existing_df = pd.read_excel(self.excel_path)
            combined_df = pd.concat([existing_df, df], ignore_index=True)
            combined_df.to_excel(self.excel_path, index=False)
        else:
            df.to_excel(self.excel_path, index=False)
            self.file_exists = True
        
        print(f"Сохранено {len(self.buffer)} строк")
        self.buffer = []

    async def finalize(self):
        if self.buffer:
            await self._flush_buffer()