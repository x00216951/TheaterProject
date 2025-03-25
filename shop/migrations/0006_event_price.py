from django.db import migrations, models

class Migration(migrations.Migration):

   dependencies = [
    ('shop', '0001_initial'),
]


operations = [
        migrations.AddField(
            model_name='event',
            name='price',
            field=models.DecimalField(max_digits=6, decimal_places=2, default=0),
        ),
    ]
