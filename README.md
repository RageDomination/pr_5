# 🧪 Модульне тестування з використанням pytest

## 📌 Опис проєкту

Цей проєкт демонструє основи автоматизованого тестування програмного забезпечення за допомогою Python та фреймворку **pytest**, а також стандартного модуля **unittest**.

У проєкті реалізовано прості функції та набір тестів для перевірки їх коректності з використанням різних підходів тестування: фікстури, параметризація, маркери, перевірка винятків та assert-тести.

---

## ⚙️ Функції проєкту

- `add(a, b)` — додавання двох чисел
- `divide(a, b)` — ділення двох чисел
- `is_even(n)` — перевірка, чи є число парним
- <img width="211" height="182" alt="image" src="https://github.com/user-attachments/assets/3e5b8b02-882f-4a25-9c6a-8e5f66317ece" />


---

## 🧪 Використані підходи тестування

- pytest тести
- <img width="1007" height="215" alt="image" src="https://github.com/user-attachments/assets/8d2f11aa-4978-4ca0-a171-7031fd7115ac" />
- фікстури (`@pytest.fixture`)
- <img width="427" height="145" alt="image" src="https://github.com/user-attachments/assets/411bb98c-54e6-406e-9d3b-b9aff69ae6d5" />
- параметризація (`@pytest.mark.parametrize`)
- <img width="394" height="105" alt="image" src="https://github.com/user-attachments/assets/04e938a8-6ea1-4879-b13b-1956e5719eb9" />
- маркери (`skip`, `xfail`)
- <img width="368" height="91" alt="image" src="https://github.com/user-attachments/assets/96288a35-9d85-4468-9fce-3ea1c3d05084" />
- <img width="231" height="102" alt="image" src="https://github.com/user-attachments/assets/03d44f68-827a-428d-a928-6a7208751119" />
- перевірка винятків (`pytest.raises`)
- assert-тести
- <img width="589" height="197" alt="image" src="https://github.com/user-attachments/assets/9e06be7d-b1aa-4f9e-8309-4d919ee88b53" />
- <img width="411" height="76" alt="image" src="https://github.com/user-attachments/assets/f6b96909-70f2-40c2-9ab5-49845774c068" />
- unittest-тести
- <img width="1096" height="177" alt="image" src="https://github.com/user-attachments/assets/d033848c-d397-43f8-a0fe-81901b063d26" />


---

## 📁 Структура проєкту

```text
app.py
test_pytest.py
test_markers.py
test_assert.py
test_unittest.py
README.md
CONTRIBUTING.md
