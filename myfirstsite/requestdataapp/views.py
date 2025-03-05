from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from django.core.files.storage import FileSystemStorage

def process_get_view(request: HttpRequest) -> HttpResponse:
    a = request.GET.get("a", "")
    b = request.GET.get("b", "")
    result = a + b

    context = {
        "a": a,
        "b": b,
        "result": result,
    }
    return render(request, "requestdataapp/request-query-params.html", context=context)


def user_form(request: HttpRequest) -> HttpResponse:
    return render(request, "requestdataapp/user-bio-form.html")


def handel_file_upload(request: HttpRequest) -> HttpResponse:
    """Функция для загрузки файла с диска с контролем размера файла"""
    if request.method == "POST" and request.FILES.get("myfile"):
        # считываем файл
        myfile = request.FILES["myfile"]
        file_size = myfile.size
        if int(file_size) <= 102400:
            # создать экземпляр помощника для сохранения файлов
            fs = FileSystemStorage()
            # сохранить в файловой системе (возрщает имя файла)
            filename = fs.save(myfile.name, myfile)
            file_siz_k = round(int(file_size) / 1024, 3)
            print("Save file", filename, "file size:", int(file_size))
        else:
            file_siz_k = round(int(file_size) / 1024, 3)
            message = f"Forbidden to upload files with a fle size of more than 100K. Fie {myfile.name} has size {file_siz_k}"
            context = {
                "message": message,
            }

            return render(request, "requestdataapp/info-message.html", context=context)
    return render(request, "requestdataapp/file-upload.html")


