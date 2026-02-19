# Temperature Converter / Конвертер температур

## English version

### 🧮 Description

A console application for converting temperatures between Celsius, Fahrenheit, and Kelvin.

The program supports two input modes: manual entry from the keyboard and batch processing from a text file.

---

### ⚙️ Features

- Convert between °C, °F, and K
- Two input modes:
  - Interactive console mode
  - Batch file mode (input.txt → output.txt)
- Input validation and error handling
- Results rounded to 2 decimal places

---

### 💻 Requirements

- Python 3.6 or higher (no additional libraries)

---

### 🚀 Installation & Running

1. Download temperature_converter.py
2. Run:

python temperature_converter.py

---

### 📖 Usage

#### Main Menu

1 - Console input  
2 - File input  
0 - Exit

---

#### Console mode

Enter value, source unit (C/F/K), target unit (C/F/K).

Example:

Value: 100  
From: C  
To: F  
→ Result: 212.00 °F

---

#### File mode

Create input.txt with lines like:

100 C F  
0 K C  
32 F K  

Results are saved to output.txt.

---

### ⚠️ Error Messages

- Non-numeric input → error message  
- Invalid unit → error message  
- Missing input.txt → error message  

---

### 🧪 Examples

#### Console

Choose mode: 1  
Enter value: 25  
From: C  
To: F  
→ Result: 77.00 °F

#### File

input.txt:

0 C F  
100 F C  

Output:

0.0 °C → 32.0 °F  
100.0 °F → 37.78 °C  

---

### 📁 Project Structure

.
├── temperature_converter.py   # Main program  
├── input.txt                  # Input file (optional, user-created)  
├── output.txt                 # Output file (generated)  
└── README.md                  # Documentation  

---

### 🧹 Code Style

The code follows PEP 8 guidelines and is formatted for readability.

---

### 👤 Author

Sh.I. Khudoyberdiev  
Year: 2026
Institution: KGB POU HPET
Contacts: khudoiberdiev2000@gmail.com

---

## Русская версия

### 🧮 Описание

Консольное приложение для перевода температуры между шкалами Цельсия, Фаренгейта и Кельвина.

Поддерживаются два режима: ручной ввод с клавиатуры и пакетная обработка из файла.

---

### ⚙️ Возможности

- Перевод между °C, °F и K
- Два режима:
  - Интерактивный (консоль)
  - Пакетный (input.txt → output.txt)
- Проверка ввода и обработка ошибок
- Результаты округляются до 2 знаков

---

### 💻 Требования

- Python 3.6 или выше (дополнительные библиотеки не требуются)

---

### 🚀 Установка и запуск

1. Скачайте temperature_converter.py
2. Запустите:

python temperature_converter.py

---

### 📖 Использование

#### Главное меню

1 - Ввод через консоль  
2 - Ввод из файла  
0 - Выход  

---

#### Консольный режим

Введите значение, исходную единицу (C/F/K), целевую единицу (C/F/K).

Пример:

Значение: 100  
Из: C  
В: F  
→ Результат: 212.00 °F

---

#### Файловый режим

Создайте input.txt со строками вида:

100 C F  
0 K C  
32 F K  

Результаты сохраняются в output.txt.

---

### ⚠️ Сообщения об ошибках

- Не число → сообщение об ошибке  
- Неверная единица → сообщение об ошибке  
- Нет файла input.txt → сообщение об ошибке  

---

### 🧪 Примеры

#### Консоль

Выберите режим: 1  
Введите значение: 25  
Из: C  
В: F  
→ Результат: 77.00 °F

#### Файл

input.txt:

0 C F  
100 F C  

Результат в output.txt:

0.0 °C → 32.0 °F  
100.0 °F → 37.78 °C  

---

### 📁 Структура проекта

.
├── temperature_converter.py   # Основной файл программы  
├── input.txt                  # Входной файл (создаётся пользователем)  
├── output.txt                 # Файл с результатами (генерируется)  
└── README.md                  # Документация  

---

### 🧹 Стиль кода

Код соответствует стандарту PEP 8 и оформлен для удобочитаемости.

---

### 👤 Автор

Ш.И. Худойбердиев  
Год: 2026
Учреждение: КГБ ПОУ ХПЭТ
Контакты: khudoiberdiev2000@gmail.com
