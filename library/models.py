from django.db import models

class Author(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ismi")
    last_name = models.CharField(max_length=50, verbose_name="Familiyasi")
    birth_date = models.DateField(verbose_name="Tug'ilgan sanasi")
    country = models.CharField(max_length=50, verbose_name="Davlat")

    class Meta:
        verbose_name = "Muallif"
        verbose_name_plural = "Mualliflar"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class AuthorProfile(models.Model):
    author = models.OneToOneField(Author, on_delete=models.CASCADE, related_name='profile', verbose_name="Muallif")
    biography = models.TextField(verbose_name="Biografiyasi")
    email = models.EmailField(verbose_name="Elektron pochtasi")
    website = models.URLField(blank=True, null=True, verbose_name="Veb-sayti")

    class Meta:
        verbose_name = "Muallif Profili"
        verbose_name_plural = "Muallif Profillari"

    def __str__(self):
        return f"Profile of {self.author.first_name}"

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="Kategoriya nomi")

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def __str__(self):
        return self.name

class Publisher(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nashriyot nomi")
    address = models.CharField(max_length=200, verbose_name="Manzili")
    established_year = models.IntegerField(verbose_name="Tashkil etilgan yili")

    class Meta:
        verbose_name = "Nashriyot"
        verbose_name_plural = "Nashriyotlar"

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Kitob nomi")
    author = models.ForeignKey(Author, on_delete=models.PROTECT, related_name='books', verbose_name="Muallif")
    publisher = models.ForeignKey(Publisher, on_delete=models.SET_NULL, null=True, blank=True, related_name='books', verbose_name="Nashriyot")
    categories = models.ManyToManyField(Category, related_name='books', verbose_name="Kategoriyalar")
    published_year = models.IntegerField(verbose_name="Nashr etilgan yili")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Narxi")

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"

    def __str__(self):
        return f"{self.title} - {self.author}"

class Member(models.Model):
    full_name = models.CharField(max_length=100, verbose_name="To'liq ismi (F.I.Sh)")
    phone = models.CharField(max_length=20, verbose_name="Telefon raqami")
    joined_date = models.DateField(auto_now_add=True, verbose_name="A'zo bo'lgan sana")

    class Meta:
        verbose_name = "A'zo"
        verbose_name_plural = "Kutubxona A'zolari"

    def __str__(self):
        return self.full_name

class DefaultLibrary(models.Model):
    name = models.CharField(max_length=100, default="Markaziy filial", verbose_name="Filial nomi")

    class Meta:
        verbose_name = "Kutubxona Filiali"
        verbose_name_plural = "Kutubxona Filiallari"

    def __str__(self):
        return self.name

class Borrow(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrows', verbose_name="Kitob")
    member = models.ForeignKey(Member, on_delete=models.DO_NOTHING, related_name='borrows', verbose_name="Kutubxona a'zosi")
    library = models.ForeignKey(DefaultLibrary, on_delete=models.SET_DEFAULT, default=1, related_name='borrows', verbose_name="Kutubxona filial")
    borrow_date = models.DateField(auto_now_add=True, verbose_name="Ijaraga berilgan sana")
    return_date = models.DateField(null=True, blank=True, verbose_name="Qaytarilgan sana")

    class Meta:
        verbose_name = "Ijara"
        verbose_name_plural = "Kitob Ijaralari"

    def get_return_status(self):
        if not self.return_date:
            return "Qaytarilmagan"
        return str(self.return_date)

    def __str__(self):
        return f"{self.book.title} -> {self.member.full_name}"