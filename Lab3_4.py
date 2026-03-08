from typing import List

class Student:
    """Класс, представляющий студента"""

    university: str = "ПсковГУ"
    faculty: str = "Информационных технологий"

    def __init__(self,
                 full_name: str,
                 group: str,
                 course: int,
                 student_id: str,
                 average_score: float) -> None:
        """
        Инициализация объекта студента

        Args:
            full_name: Полное имя студента
            group: Номер группы
            course: Курс
            student_id: Номер студенческого билета
            average_score: Средний балл
        """
        self.full_name: str = full_name
        self.group: str = group
        self.course: int = course
        self.student_id: str = student_id
        self.average_score: float = average_score
        self.homework: List[str] = []
    def __str__(self) -> str:
        """Магический метод для строкового представления"""
        return f"{self.full_name} (гр. {self.group}), {self.course} курс"

    def submit_homework(self, homework_name: str) -> None:
        """Сдача домашнего задания по дисциплине"""
        self.homework.append(homework_name)
        print(f"✓ Сдано домашнее задание: {homework_name}")

    def check_homework(self, homework_name: str) -> bool:
        """Проверка, сдано ли конкретное домашнее задание"""
        return homework_name in self.homework

    def get_homework_count(self) -> int:
        """Получение количества сданных домашних заданий"""
        return len(self.homework)

    def get_info(self) -> str:
        """Получение полной информации о студенте"""
        return (f"Студент: {self.full_name}\n"
                f"Группа: {self.group}\n"
                f"Курс: {self.course}\n"
                f"Номер студенческого: {self.student_id}\n"
                f"Средний балл: {self.average_score}\n"
                f"Сдано ДЗ: {self.get_homework_count()}")

student1 = Student(
    full_name="Иванов Степан Романович",
    group="0482-06",
    course=2,
    student_id="СТУ-2024-001",
    average_score=4.5
)

student2 = Student(
    full_name="Васильев Карась Дмитриевич",
    group="0482-06",
    course=2,
    student_id="СТУ-2024-002",
    average_score=4.8
)

if __name__ == "__main__":
    print("=" * 60)
    print("ИНФОРМАЦИЯ О СТУДЕНТАХ")
    print("=" * 60)

    print(student1)
    print(student2)
    print(f"Университет: {Student.university}")
    print(f"Факультет: {Student.faculty}")

    print("\n" + "=" * 60)
    print("СДАЧА ДОМАШНИХ ЗАДАНИЙ")
    print("Дисциплина: Технологии обработки информации")
    print("=" * 60)

    print(f"\n▶ {student1.full_name}:")
    student1.submit_homework("Лабораторная работа №1")
    student1.submit_homework("Лабораторная работа №2")

    print(f"\n▶ {student2.full_name}:")
    student2.submit_homework("Лабораторная работа №1")

    print("\n" + "=" * 60)
    print("ПРОВЕРКА СДАННЫХ ЗАДАНИЙ")
    print("=" * 60)

    print(f"\n▶ {student1.full_name}:")
    lab1_done = student1.check_homework("Лабораторная работа №1")
    lab2_done = student1.check_homework("Лабораторная работа №2")
    lab3_done = student1.check_homework("Лабораторная работа №3")
    print(f"Лабораторная работа №1: {'✅ сдана' if lab1_done else '❌ не сдана'}")
    print(f"Лабораторная работа №2: {'✅ сдана' if lab2_done else '❌ не сдана'}")
    print(f"Лабораторная работа №3: {'✅ сдана' if lab3_done else '❌ не сдана'}")
    print(f"Всего сдано: {student1.get_homework_count()} заданий")

    print(f"\n▶ {student2.full_name}:")
    lab1_done = student2.check_homework("Лабораторная работа №1")
    lab2_done = student2.check_homework("Лабораторная работа №2")
    print(f"Лабораторная работа №1: {'✅ сдана' if lab1_done else '❌ не сдана'}")
    print(f"Лабораторная работа №2: {'✅ сдана' if lab2_done else '❌ не сдана'}")
    print(f"Всего сдано: {student2.get_homework_count()} заданий")

    print("\n" + "=" * 60)
    print("ПОЛНАЯ ИНФОРМАЦИЯ О СТУДЕНТАХ")
    print("=" * 60)

    print(f"\n{student1.get_info()}")
    print("\n" + "-" * 40)
    print(f"\n{student2.get_info()}")