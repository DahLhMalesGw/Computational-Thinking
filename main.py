"""
Student Grade Tracker
Case Study 2 - Computational Thinking 05 (2026)

TODO: Lengkapi deskripsi singkat aplikasi dan nama anggota kelompok di README.md
"""

class Course:
    """Representasi mata kuliah dengan nilai numerik dan bobot SKS."""

    def __init__(self, code: str, name: str, score: float, credits: int = 3):
        """Inisialisasi objek mata kuliah."""
        # TODO: Simpan atribut code, name, score, dan credits
        self.code = code
        self.name = name
        self.score = score
        self.credits = credits

    def get_letter_grade(self) -> str:
        """Mengonversi nilai angka ke nilai huruf menggunakan if/elif/else."""
        # TODO: Gunakan if/elif/else untuk menentukan grade (A, A-, B+, B, ..., E)
        # Contoh: if self.score >= 85: return "A"
        if self.score >= 85:
            return "A"
        elif self.score >= 80:
            return "A-"
        elif self.score >= 75:
            return "B+"
        elif self.score >= 70:
            return "B"
        elif self.score >= 65:
            return "C+"
        elif self.score >= 60:
            return "C"
        else:
            return "E"

    def get_info_tuple(self) -> tuple:
        """Mengembalikan data tetap mata kuliah dalam bentuk tuple."""
        # TODO: Return tuple berisi (code, name, score, letter_grade)
        return (self.code, self.name, self.score, self.get_letter_grade())


class Student:
    """Representasi mahasiswa yang menyimpan daftar mata kuliah (list of Course)."""

    def __init__(self, student_id: str, name: str):
        """Inisialisasi objek mahasiswa."""
        # TODO: Simpan atribut student_id, name, dan list kosong self.courses = []
        self.student_id = student_id
        self.name = name
        self.courses = []

    def add_course(self, course: Course) -> None:
        """Menambahkan objek Course ke dalam daftar mata kuliah mahasiswa."""
        # TODO: Tambahkan objek course ke self.courses
        self.courses.append(course)

    def calculate_average(self) -> float:
        """Menghitung rata-rata nilai dari seluruh mata kuliah mahasiswa."""
        # TODO: Gunakan for loop untuk menjumlahkan skor dari self.courses
        # TODO: Tangani kondisi jika list self.courses masih kosong (hindari ZeroDivisionError)
        if not self.courses:
            return 0.0
        total = 0.0
        for course in self.courses:
            total += course.score
        return total / len(self.courses)

    def get_summary(self) -> tuple:
        """Mengembalikan ringkasan data mahasiswa dalam bentuk tuple."""
        return (self.student_id, self.name, self.calculate_average())


class Gradebook:
    """Mengelola kumpulan objek Student menggunakan dictionary."""

    def __init__(self):
        """Inisialisasi gradebook dengan dictionary keyed by student_id."""
        self.students: dict[str, Student] = {}


    def add_student(self, student: Student) -> bool:
        if student.student_id not in self.students:
            self.students[student.student_id] = student
            return True
        return False

    def get_student(self, student_id: str) -> Student | None:
        """Mencari objek mahasiswa berdasarkan ID."""
        return self.students.get(student_id)

    def get_ranked_students(self) -> list:
        """Mengembalikan daftar mahasiswa yang sudah diurutkan dari nilai tertinggi."""
        return sorted(
        self.students.values(),
        key=lambda student: student.calculate_average(),
        reverse=True
    )


# ==========================================
# 2. REUSABLE FUNCTIONS (Minimal 3 fungsi di luar main)
# ==========================================

def validate_float(prompt: str, min_val: float = 0.0, max_val: float = 100.0) -> float:
    """Meminta input angka float yang valid dalam rentang tertentu."""
    while True:
        try:
            value = float(input(prompt))

            if min_val <= value <= max_val:
                return value
            else:
                print("Nilai harus antara", min_val, "dan", max_val)

        except ValueError:
            print("Input harus berupa angka!")

def validate_int(prompt: str, min_val: int = 1, max_val: int = 10) -> int:
    """Meminta input bilangan bulat (integer) yang valid dalam rentang tertentu."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"Nilai harus berupa bilangan bulat antara {min_val} dan {max_val}.")
        except ValueError:


            print("Input harus berupa bilangan bulat!")

def validate_non_empty(prompt: str) -> str:
    """Meminta input teks yang tidak boleh kosong."""
    while True:
        text = input(prompt).strip()

        if text:
            return text
        else:
            print("Input tidak boleh kosong!")


def calculate_class_average(gradebook: Gradebook) -> float:
    """Menghitung rata-rata nilai keseluruhan kelas dari mahasiswa yang punya nilai."""
    if not gradebook.students:
        return 0.0
    total = 0.0
    graded_students = 0
    for student in gradebook.students.values():
        if student.courses:
            total += student.calculate_average()
            graded_students += 1
    if graded_students == 0:
        return 0.0
    return total / graded_students


def display_menu() -> None:
    """Menampilkan menu utama aplikasi."""
    print("\n=== STUDENT GRADE TRACKER ===")
    print("1. Tambah Mahasiswa")
    print("2. Tambah Nilai Mata Kuliah")
    print("3. Lihat Profil & Nilai Mahasiswa")
    print("4. Lihat Peringkat Mahasiswa (Ranking)")
    print("5. Rata-rata Kelas")
    print("0. Keluar")


# ==========================================
# 3. MAIN PROGRAM (while loop + match/case)
# ==========================================

def main() -> None:
    """Fungsi utama untuk menjalankan aplikasi secara interaktif."""
    gradebook = Gradebook()
    running = True

    while running:
        display_menu()
        choice = input("Pilih menu (0-5): ").strip()

        # Wajib menggunakan match/case (Python 3.10+)
        match choice:
            case "1":
                student_id = validate_non_empty("Masukkan ID Mahasiswa: ")
                name = validate_non_empty("Masukkan Nama Mahasiswa: ")
                student = Student(student_id, name)
                if gradebook.add_student(student):
                    print(f"Mahasiswa '{name}' ({student_id}) berhasil ditambahkan.")
                else:
                    print(f"Gagal: Mahasiswa dengan ID '{student_id}' sudah terdaftar.")

            case "2":
                student_id = validate_non_empty("Masukkan ID Mahasiswa: ")
                student = gradebook.get_student(student_id)
                if student is None:
                    print(f"Mahasiswa dengan ID '{student_id}' tidak ditemukan.")
                else:
                    code = validate_non_empty("Masukkan Kode Mata Kuliah: ")
                    name = validate_non_empty("Masukkan Nama Mata Kuliah: ")
                    score = validate_float("Masukkan Nilai (0-100): ", 0.0, 100.0)
                    credits = int(validate_float("Masukkan Jumlah SKS: ", 1.0, 10.0))
                    course = Course(code, name, score, credits)
                    student.add_course(course)
                    print(f"Nilai mata kuliah '{name}' berhasil ditambahkan untuk {student.name}.")

            case "3":
                student_id = validate_non_empty("Masukkan ID Mahasiswa: ")
                student = gradebook.get_student(student_id)
                if student is None:
                    print(f"Mahasiswa dengan ID '{student_id}' tidak ditemukan.")
                else:
                    print(f"\nID: {student.student_id} | Nama: {student.name}")
                    if not student.courses:
                        print("Belum ada mata kuliah yang tercatat.")
                    else:
                        print(f"{'Kode':<10} {'Mata Kuliah':<25} {'SKS':<5} {'Nilai':<8} {'Grade':<6}")
                        print("-" * 60)
                        for course in student.courses:
                            code, name, score, grade = course.get_info_tuple()
                            print(f"{code:<10} {name:<25} {course.credits:<5} {score:<8.2f} {grade:<6}")
                        print("-" * 60)
                        print(f"Rata-rata: {student.calculate_average():.2f}")

            case "4":
                ranked = gradebook.get_ranked_students()
                if not ranked:
                    print("Belum ada data mahasiswa di gradebook.")
                else:
                    print(f"\n{'Rank':<6} {'ID':<12} {'Nama':<25} {'Rata-rata':<10}")
                    print("-" * 56)
                    for idx, student in enumerate(ranked, start=1):
                        sid, sname, avg = student.get_summary()
                        print(f"{idx:<6} {sid:<12} {sname:<25} {avg:<10.2f}")

            case "5":
                class_avg = calculate_class_average(gradebook)
                print(f"Rata-rata nilai keseluruhan kelas: {class_avg:.2f}")

            case "0":
                print("Keluar dari program. Sampai jumpa!")
                running = False

            case _:
                print("Pilihan tidak valid. Silakan masukkan angka 0-5.")


if __name__ == "__main__":
    main()