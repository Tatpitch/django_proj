import csv
from django.db.models import QuerySet
from django.db.models.options import Options
from django.http import HttpRequest, HttpResponse


class ExportAsCSVMixin:
    """
    Класс-примесь для добавления в отдельные модели возможности вывода
    выделенных сущностей в csv-файл
    """
    def export_csv(self, request: HttpRequest, queryset: QuerySet):
        # список доступных полей
        meta: Options = self.model._meta
        field_names = [field.name for field in meta.fields]
        # куда выводить данные
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f"attachment: filename={meta}_export.csv"

        csv_writer = csv.writer(response)
        csv_writer.writerow(field_names)
        for obj in queryset:
            csv_writer.writerow([getattr(obj, field) for field in field_names])

        return response
    export_csv.shot_description = "Export CSV"
