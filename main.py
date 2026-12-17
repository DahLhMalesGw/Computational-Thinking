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
        total_score = sum(course.score for course in self.courses)
        return total_score / len(self.courses)

    def get_summary(self) -> tuple:
        """Mengembalikan ringkasan data mahasiswa dalam bentuk tuple."""
        return (self.student_id, self.name, self.calculate_average())


class Gradebook:
    """Mengelola kumpulan objek Student menggunakan dictionary."""

    def __init__(self):
        """Inisialisasi gradebook dengan dictionary keyed by student_id."""
        # TODO: Buat dictionary kosong self.students = {}
        self.students = {}

    def add_student(self, student: Student) -> bool:
        """Menambahkan mahasiswa baru ke gradebook."""
        # TODO: Cek apakah student.student_id sudah ada di self.students
        # TODO: Jika belum ada, masukkan dan return True; jika sudah ada, return False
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


def validate_non_empty(prompt: str) -> str:
    """Meminta input teks yang tidak boleh kosong."""
    while True:
        text = input(prompt).strip()

        if text:
            return text
        else:
            print("Input tidak boleh kosong!")


def calculate_class_average(gradebook: Gradebook) -> float:
    """Menghitung rata-rata nilai keseluruhan kelas."""
    # TODO: Gunakan for loop untuk mengiterasi seluruh mahasiswa di gradebook
    # TODO: Tangani kondisi jika gradebook belum memiliki data
    pass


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
                # TODO: Minta ID dan Nama menggunakan validate_non_empty()
                # TODO: Buat objek Student dan masukkan ke gradebook
                # TODO: Berikan pesan sukses atau gagal (jika ID duplikat)
                pass

            case "2":
                # TODO: Minta student_id dan cari di gradebook
                # TODO: Jika ditemukan, minta kode matkul, nama matkul, skor (validate_float), dan SKS
                # TODO: Buat objek Course dan panggil student.add_course()
                pass

            case "3":
                # TODO: Minta student_id dan tampilkan tabel nilai menggunakan for loop
                # TODO: Gunakan format kolom yang rapi (contoh: f"{code:<10} {name:<25} ...")
                pass

            case "4":
                # TODO: Panggil gradebook.get_ranked_students()
                # TODO: Tampilkan peringkat mahasiswa dalam format tabel dengan for loop
                pass

            case "5":
                # TODO: Panggil calculate_class_average(gradebook) dan tampilkan hasilnya
                pass

            case "0":
                print("Keluar dari program. Sampai jumpa!")
                running = False

            case _:
                print("Pilihan tidak valid. Silakan masukkan angka 0-5.")


if __name__ == "__main__":
    main()