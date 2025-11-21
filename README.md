## Установка и запуск
```bash
pip install -r requirements.txt
python main.py --files employyes1.csv employyes2.csv --report performance
```

## Добавление нового отчета
Создайте класс в `reports.py` (наследуется от `BaseReport`) и зарегистрируйте в `ReportFactory._reports` в `main.py`.

## Тесты
```bash
pytest
```

