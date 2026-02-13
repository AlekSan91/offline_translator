# Online Translator 🌐

Short description:
A lightweight tool for instant text translation without relying on cloud APIs. Works completely offline using the Argos Translate library. Useful when you need translation privacy, work without internet, or simply don't want to pay for translation services.

Use cases:
You have sensitive documents that shouldn't be sent to Google or Yandex servers. Or you're traveling somewhere without stable internet but need to translate text. Maybe you just don't want to deal with API keys, rate limits, and monthly subscriptions. This program gives you instant, private translations right on your machine.

---

Краткое описание:
Лёгкая программа для мгновенного перевода текста без использования облачных API. Работает полностью офлайн на основе библиотеки Argos Translate. Пригодится, когда нужна конфиденциальность перевода, работа без интернета или просто не хочется платить за сервисы перевода.

Где может использоваться программа:
У вас есть конфиденциальные документы, которые не хочется отправлять на сервера Google или Яндекс. Или вы путешествуете там, где нестабильный интернет, но нужно переводить текст. А может, вы просто устали от API-ключей, лимитов запросов и ежемесячных подписок. Эта программа делает перевод мгновенно и приватно — прямо на вашем компьютере.

## 🔧 Установка
1. Склонируй репозиторий:
   ```bash
   git clone https://github.com/aleksan91/online_translator
   ```
2. Установи зависимости:
   ```bash
   pip install -r requirements.txt
   ```

## 🛠 Использование
Запуск проекта:
```bash
python translator.py
```
Или используй как модуль в своём коде:
```python
from translator import translate
result = translate("Привет, мир!", "ru", "en")
print(result)  # 'Hello, World!'
```

## 📦 Ручная установка языковых моделей

После установки зависимостей необходимо скачать языковые модели для перевода.   
Это делается один раз, после чего перевод работает полностью офлайн.

**Автоматическая установка:**
```bash
python setup_models.py
```

Скрипт `setup_models.py` автоматически:
- Подключается к репозиторию Argos Translate
- Скачивает необходимые языковые пары (французский → английский, английский → русский)
- Устанавливает их в систему

Процесс занимает 1–2 минуты в зависимости от скорости интернета.  
Размер скачиваемых файлов: ~100–200 МБ.

**Что делать, если скрипт не сработал:**
1. Проверьте подключение к интернету
2. Запустите скрипт повторно — скачивание продолжится с места остановки
3. Альтернативно, модели можно установить вручную через команду Python:
   ```bash
   python -c "import argostranslate.package; argostranslate.package.update_package_index(); [argostranslate.package.install_from_path(pkg.download()) for pkg in argostranslate.package.get_available_packages() if (pkg.from_code, pkg.to_code) in [('fr','en'), ('en','ru')]]"
   ```

После успешной установки моделей программа готова к работе без доступа в интернет.

## ⚠️ Внимание
Если не устанавливать вручную языковые пакеты, то при первом запуске программа автоматически скачает языковые модели (~100–200 МБ). Это делается один раз, после чего перевод работает полностью офлайн.

## ⚠️ Зависимости
Программа использует [Argos Translate](https://github.com/argosopentech/argos-translate) (лицензия MIT) — открытую библиотеку для перевода на основе OpenNMT.

## 📜 Лицензия
Этот проект является проприетарным.
© 2025 [Алексей Санников]. Все права защищены.
- Запрещено копирование, распространение и модификация кода без моего письменного разрешения.
- Для использования в коммерческих или образовательных целях [свяжись со мной](mailto:alekseysannikov@mail.ru).
