import csv
from django.core.management.base import BaseCommand
from recipes.models import Ingredient


class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str)

    def handle(self, *args, **options):
        file_path = options['file_path']
        created = 0
        updated = 0

        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f, fieldnames=['name', 'measurement_unit'])
            for row in reader:
                _, created_flag = Ingredient.objects.get_or_create(
                    name=row['name'], measurement_unit=row['measurement_unit']
                )
                if created_flag:
                    created += 1
                else:
                    updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Готово. Создано: {created}, уже были {updated}'
            )
        )


# vekuchis
