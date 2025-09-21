import asyncio
from services.search_service.service import SearchService
from services.excel.service import ExcelService

async def main():
    PROXY_URLS = [
        "socks5://keQ4En:CeUBuesYy4na@46.138.251.182:64042"
    ]
    
    input_file = "data/data.xlsx"
    output_file = "data/handled_data.xlsx"
    
    excel_service = ExcelService(output_file)
    search_service = SearchService(proxy_urls=PROXY_URLS)
    
    start_row = ExcelService.ask_starting_row()
    print(f"Начинаем обработку с строки {start_row + 1}")
    
    excel_data = await excel_service.parse_excel(input_file)
    
    data_to_process = excel_data[start_row:]
    
    for i, record in enumerate(data_to_process, start=start_row):
        try:
            print(f"Обработка записи {i + 1}/{len(excel_data)}: ID {record['ID товара']}")
            
            search_query = record["ID товара"]
            search_result = await search_service.search(search_query)
            
            buffer = {
                "ID в компании": record["ID в компании"],
                "Название модели": search_result,
                "ID товара": search_query
            }
            
            await excel_service.add_data(buffer)
            
            if (i + 1) % 100 == 0:
                print(f"Обработано {i + 1} строк")
                
        except Exception as e:
            print(f"Ошибка при обработке строки {i + 1}: {str(e)}")
            continue
    
    await excel_service.finalize()
    print(f"Обработка завершена. Всего обработано строк: {len(data_to_process)}")

if __name__ == "__main__":
    asyncio.run(main())